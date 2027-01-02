#pragma once

/*
 * Copyright (c) 2026 Vincent Mayeski / M2 Tech (16425640 Canada Inc.).
 * Contact: mayeski@gmail.com | https://www.linkedin.com/in/vmayeski/
 *
 * Licensed under the MIT License. See LICENSE file in the project root.
 */

#include <algorithm>
#include <functional>
#include <limits>
#include <vector>
#include <list>
#include <deque>
#include <unordered_map>
#include <set>
#include <queue>
#include <iostream>
#include <fstream>
#include "actors/Actor.hpp"
#include "actors/act/Manager.hpp"
#include "frame/ob/act/OB_Abstract.hpp"
#include "actors/msg/Shutdown.hpp"
#include "actors/msg/Start.hpp"
#include "chutil/Time.hpp"
#include "frame/mda/msg/Data.hpp"
#include "frame/mda/msg/Subscribe.hpp"
#include <boost/circular_buffer.hpp>
#include "frame/ob/msg/CheckBook.hpp"
#include "frame/ob/msg/CheckSim.hpp"
#include "chutil/places.hpp"
#include "actors/msg/Set.hpp"
#include "zlib.h"
#include "chutil/accumulators.hpp"
#include "chutil/hash_map.hpp"
#include "frame/cons/msg/Get.hpp"
#include <boost/property_tree/ptree.hpp>
#include <boost/property_tree/info_parser.hpp>
#include "frame/ob/FillSlate.hpp"
// std::flat_map is C++23 but not yet supported by clang, use std::map as fallback
#if __has_include(<flat_map>) && defined(__cpp_lib_flat_map)
#include <flat_map>
#else
#include <map>
namespace std {
  template<typename K, typename V>
  using flat_map = std::map<K, V>;
}
#endif

using payload_ptr_t = boost::intrusive_ptr<const frame::mda::msg::data_pay_load>;

namespace frame
{
  namespace ob
  {

    class OrderQ;
    class Order;

    namespace act
    {
      class OB : public actors::Actor, public OB_Abstract
      {

        uint num_exec = 0;
        uint num_add = 0;

        // pred

        bool has_pred=false;

        bool is_option = false;

        std::vector<double> latency;

        struct order_info_t
        {
          uint64_t chopid;
          uint64_t xoid;
          double px;
          uint32_t sz;
          en::bs side;
        };

        uint64_t data_handler_enter = 0;
        uint32_t data_handler_cnt_trad = 0;
        uint32_t data_handler_cnt_eob = 0;
        static constexpr uint interval = 4096;
        static constexpr uint interval_short = 256;

        uint32_t bookoid = 0;
        uint32_t prevrecid = 0;

        uint64_t txtim_epoch = 0, sendtim_epoch = 0, handlerendtim = 0;
        uint64_t last_bbo_notify_tim = 0;  // Track last BBO notification time for throttling 


        int32_t volumefound = 0, volumembp = 0, volumeall = 0;

        bool is_in_recovery = false;
        bool have_new_payload = false;


        std::flat_map<uint64_t, order_info_t> ordermap;

        typedef std::vector<OrderQ *> qvec_t;
        qvec_t askqs;
        qvec_t bidqs;

        int best_bid; // best of best bid
        int best_ask; // best of best ask

        //
        // Price ladder. The queue for price `px` is at slot `px & ring_mask`.
        //
        // By default ring_mask is all ones and the ladder holds maxpx+2 slots,
        // so slot == price, as it always has been.
        //
        // With `ladder_ticks` N in the ctor's ptree the ladder is a ring of N
        // slots per side (N a power of two). Each side holds a window of N
        // prices hanging from its top -- the best price holding ANY order,
        // real or sim:
        //
        //   bid: [bid_top - N + 1, bid_top]      ask: [ask_bot, ask_bot + N - 1]
        //
        // N consecutive prices fall in N different slots, so nothing collides
        // while every order is inside its window. A new top flushes the levels
        // that fall off the far end (ring_place); an ADD below the window is
        // not placed. Either way a real order stays in ordermap, so a CHANGE
        // that later moves it inside the window places it. bid_top/ask_bot may
        // be stale -- above/below the true top after its level emptied -- and
        // are settled
        // only when an ADD would otherwise fall outside the window. best_bid and
        // best_ask are computed exactly as without the ring, from real orders.
        //
        // Reads outside the window get empty_q, so walks that look past the
        // touch (stray fills, the cross check) see an empty level there, which
        // is what the full ladder held.
        uint32_t ring_mask = ~0u;
        int ring_n = 0;                       // 0 = ring off
        int bid_top = 0;                      // ring: 0 = no bid orders
        int ask_bot = std::numeric_limits<int>::max(); // ring: max = no ask orders
        OrderQ *empty_q = nullptr;
        uint64_t num_ring_dropped = 0;        // ADDs below the window
        uint64_t num_ring_flushed = 0;        // orders flushed off the far end

        bool in_bid_win(int px) const noexcept
        {
          return bid_top != 0 && px <= bid_top && px > bid_top - ring_n;
        }
        bool in_ask_win(int px) const noexcept
        {
          return ask_bot != std::numeric_limits<int>::max() &&
                 px >= ask_bot && px < ask_bot + ring_n;
        }
        OrderQ *bq(int px) const noexcept
        {
          if (CHUNLIKELY(ring_n) && !in_bid_win(px))
            return empty_q;
          return bidqs[uint32_t(px) & ring_mask];
        }
        OrderQ *aq(int px) const noexcept
        {
          if (CHUNLIKELY(ring_n) && !in_ask_win(px))
            return empty_q;
          return askqs[uint32_t(px) & ring_mask];
        }
        OrderQ *sq(const qvec_t &v, int px) const noexcept
        {
          return &v == &bidqs ? bq(px) : aq(px);
        }
        // Lowest bid / highest ask price the ladder can hold right now. Bounds
        // for walks that would otherwise run to 1 / maxprice-1.
        int bid_floor() const noexcept
        {
          return ring_n ? std::max(1, bid_top - ring_n + 1) : 1;
        }
        int ask_ceil() const noexcept
        {
          return ring_n && ask_bot != std::numeric_limits<int>::max()
                     ? std::min(maxprice - 1, ask_bot + ring_n - 1)
                     : maxprice - 1;
        }
        bool ring_accepts(en::bs side, int px) noexcept;
        void ring_place(en::bs side, int px) noexcept;
        void ring_flush_slot(qvec_t &v, int px) noexcept;

        bfile::l3_mbo_v2_t current_mbo;

        int incr;
        uint64_t start_debug = 0;
        bool debug = false, print_stats = false;
        int_fast64_t shufflecntr = 0, lowpriodatacnt = 0;
        uint64_t currtim = 0; // not needed?
        uint64_t last_tx_tim =0, last_recovery_tx_tim=0;
        std::list<Actor *> bbbosubs;
        std::vector<Actor *> hiprio_datasubs, lowprio_datasubs;
        //std::list<frame::mda::msg::point::bin_point> points;
        // order book output for debug
        std::ofstream ob_file;
        // en::x venue; // hack -- should be priv access through msg only
        int ex_sym_id = 0;
        uint sym = 0;
        char name[256];
        // ref::Asset* a;
        bool do_cross_check;
        // transactTime of the last payload seen. The no-cross check fires when
        // this changes, i.e. once every record of a transaction is applied.
        uint64_t xcheck_tx = 0;
        // MBO records dropped for an impossible price (see data_handler).
        uint64_t num_bad_px = 0;
        // Real orders cancelled to uncross the book on the LIVE path (see the
        // note at the head of OB::add). Should be 0. Non-zero means the book
        // was crossed and we deleted exchange orders to carry on, so anything
        // priced in that window is suspect. Reported at shutdown beside
        // num_bad_px.
        uint64_t num_cross_recover = 0;
        // Transactions after which the book was crossed in SIMULATION. Not fatal
        // (1/1/2027, see process_market_data); reported at shutdown.
        uint64_t num_cross_seen = 0;
        uint64_t first_cross_tx = 0, last_cross_tx = 0;
        // LIVE: real orders that reached the contra touch in the current transaction,
        // uncrossed at its end if still crossing (OB::resolve_crosses, note at OB::add).
        struct pending_cross_t { en::bs side; int px; en::x venue; uint64_t txtim; };
        std::vector<pending_cross_t> pending_crosses;

        std::ofstream obfile;

        uint64_t prev_xoid; // to keep track of triggers

        //std::vector<pricers::abs_pricer *> pricers;
        //void price(mda::msg::data_pay_load *) noexcept;
        bool has_pricers;
        std::string stats_fname;
        int maxprice;

        // EXECs are slated until the filled order's own book record arrives
        // (a trade record has no price; an order modified to cross is still
        // in the book at its OLD price when the trade arrives). Released as
        // RESTING -> process_q, or dropped as the AGGRESSOR's own fill.
        // Rules and tests: frame/ob/FillSlate.hpp, unit_test/src/test_fill_slate.cpp.
        // RELEASE_AT_OWN_RECORD: an undecided EXEC must be processed before
        // its order's CANC/CANCD removes the order, or process_q finds no
        // order and drops it (sim orders queued ahead are then never filled).
        frame::ob::FillSlate<payload_ptr_t> exec_slate{frame::ob::Release::AT_OWN_RECORD};

        // vwap_acc vacc;
        // presh_acc pacc;
        // rng_acc racc;

#ifdef USEPOINTPLACES
        std::array<pint, NLEVELS>
#else
        std::array<int, NLEVELS>
#endif
            bid_px, ask_px, bid_sz, ask_sz, cbid_sz, cask_sz;

#ifdef USEPOINTPLACES
        std::array<pdouble, NLEVELS>
#else
        std::array<double, NLEVELS>
#endif
            ba;

        actor_ptr binrec;
        actors::ActorRef som;
        actors::Manager *man;

        //
        // MBP order book
        //
        std::array<uint32_t, 10> mbp_bid_sz, mbp_ask_sz;
        std::array<int32_t, 10> mbp_bid_px, mbp_ask_px;
        std::array<uint32_t, 10> impl_bid_sz, impl_ask_sz;
        std::array<int32_t, 10> impl_bid_px, impl_ask_px;

        //
        // last good payload
        //
        payload_ptr_t last_good_payload;

        int ex_sym_id_ = -1;

      public:
        // Transactions after which the book was crossed (sim, not fatal).
        uint64_t get_num_cross_seen() const noexcept { return num_cross_seen; }

        inline int get_ex_id(int sym) override
        {
          if CHUNLIKELY (ex_sym_id_ < 0)
          {
            auto a = ref::RefData::get_asset(sym);
            ASSERT(a, "asset not found");
            ex_sym_id_ = a->sec_id;
            return ex_sym_id_;
          }
          else
            return ex_sym_id_;
        };

        inline uint get_sym() const override {
          return sym; }

        inline int get_ex_sym_id() override {
          if CHUNLIKELY (!ex_sym_id)
          {
            ex_sym_id=get_ex_id(sym);
          }
          return ex_sym_id; 
        }

        void set_ex_sym_id(uint id) override {
          ex_sym_id=id;
        }

        // int get_ex_sym_id() {
        //   ASSERT(ex_sym_id, "ex_sym_id not set");
        //   return ex_sym_id; 
        // }

        OB(
            actor_ptr binrec,
            bool do_cross_check,
            actors::Manager *man,
            uint _sym,
            boost::property_tree::ptree &_pt
            );

        ~OB();

        // 0 means no debug. Otherwise tracing starts once a record's
        // transactTime passes `_start_debug` (data_handler turns it on).
        void
        set_debug(uint64_t _start_debug = 0)
        {
          start_debug = _start_debug;
        }

        // Modelled one-way latency to the matching engine, microseconds. OB
        // holds every order of ours on del_q until ts0 + this has passed in
        // MARKET time, so it is the knob that decides how much real flow gets
        // in front of us.
        //
        // ONE setter for both, deliberately: they are not independent. A cancel
        // is slower than a new order on every real venue -- the engine has to
        // locate the resting order before it can pull it -- so cancel_us must
        // be >= order_us. With two setters the check could only test against
        // whichever value happened to be set first, and calling them in the
        // other order silently undid it.
        //
        // cancel_us < 0 means "same as the order latency": the floor of the
        // realistic range, not a separate mode.
        void set_delay(int order_us, int cancel_us = -1)
        {
          ASSERTF(cancel_us < 0 || cancel_us >= order_us,
                  boost::format("cancel latency %d us < order latency %d us: a "
                                "cancel is never faster than a new order, the "
                                "matching engine has to locate the resting "
                                "order first")
                    % cancel_us % order_us);
          delay = order_us;
          cancel_delay = cancel_us;
        }

        // Inbound feed latency, exchange -> us. Separate from set_delay because
        // the two legs are independent: a colocated trader has a short outbound
        // hop and still pays the feed's own propagation and handling.
        // Publish to a subscriber, honouring the inbound feed delay.
        //
        // feed_delay 0 sends immediately, so the default path is exactly what it
        // was. Otherwise the message waits in pub_q until a later event proves
        // that `now + feed_delay` of MARKET time has passed -- the same trick
        // del_q uses in the other direction, and for the same reason: the sim
        // has no clock of its own, only the stamps on the data.
        //
        // MARKET time, never wall clock. A replay covers an hour in under a
        // minute, so a wall-clock delay would scale with machine speed and make
        // results irreproducible. (The gunning timer made exactly that mistake.)
        void publish_delayed(actors::Actor *sub, actors::Message *m, uint64_t now) noexcept
        {
          if (!timing_on())
          {
            // The path that existed before the feed clock: bit-identical.
            if (feed_delay <= 0 || now == 0)
            {
              sub->send(m, this);
              return;
            }
            pub_q.emplace_back(now + uint64_t(feed_delay) * 1000, sub, m);
            return;
          }
          // Our own fills, acks and rejects: the engine time of the record
          // that produced them + the network hop. They come back over order
          // entry, not through the market-data publisher or our feed queue.
          if (now == 0)
          {
            sub->send(m, this);
            return;
          }
          release_at(now + uint64_t(feed_delay) * 1000, sub, m);
        }

        // Market data for subscribers. Released when the strategy has SEEN the
        // record: seen_time(tx). Under the old model (TRANSACT, no service
        // time) this is publish_delayed(tx), bit-identical.
        void publish_md(actors::Actor *sub, actors::Message *m, uint64_t tx) noexcept
        {
          if (!timing_on() || tx == 0)
          {
            publish_delayed(sub, m, tx);
            return;
          }
          release_at(seen_time(tx), sub, m);
        }

        // Send now if `release` is already due, else queue it. pub_q is kept
        // sorted by release stamp: market data waits for the publisher and our
        // own feed queue while a fill of the same record waits only for the
        // network hop, so stamps no longer arrive in order -- and drain_pub_q
        // stops at the first entry that is not due. Equal stamps keep arrival
        // order: insert after them.
        void release_at(uint64_t release, actors::Actor *sub, actors::Message *m) noexcept
        {
          if (release <= last_processed_ts)
          {
            sub->send(m, this);
            return;
          }
          auto it = pub_q.end();
          while (it != pub_q.begin())
          {
            auto prev = std::prev(it);
            if (std::get<0>(*prev) <= release) break;
            it = prev;
          }
          pub_q.emplace(it, release, sub, m);
        }

        // Which exchange clock decides when the strategy SEES a record.
        //
        //   TRANSACT  the engine's time (transactTime) + feed_delay. The
        //             default of the book itself: live and paper trading
        //             already pay the real delays, so the book must not add
        //             the exchange's on top.
        //   SENDING   the publisher's time (sendingTime) + feed_delay. What a
        //             replay should use: the exchange's own publisher delay,
        //             bursts and all, is in the recording. `sim` sets it.
        //
        // Either way our orders race the market on the ENGINE clock -- an
        // order arrives at (visible time of the record it reacted to) +
        // feed_delay + delay and is compared with each record's transactTime
        // -- and our own fills and acks come back over order entry, stamped
        // with the engine time of the record that produced them, paying the
        // network hop only.
        enum class FeedClock : uint8_t { TRANSACT = 0, SENDING = 1 };
        void set_feed_clock(FeedClock c) noexcept { feed_clock = c; }
        FeedClock get_feed_clock() const noexcept { return feed_clock; }

        // The visible time of the record whose engine time is `tx`: its
        // sendingTime under SENDING, never earlier than tx; tx itself under
        // TRANSACT, or when the record is no longer remembered (counted in
        // visible_misses()).
        uint64_t visible_time(uint64_t tx) const noexcept
        {
          if (feed_clock == FeedClock::TRANSACT || tx == 0) return tx;
          auto it = vis_of_tx.find(tx);
          if (it == vis_of_tx.end())
          {
            ++vis_misses;
            return tx;
          }
          return it->second.vis;
        }
        uint64_t visible_misses() const noexcept { return vis_misses; }

        // Our own system's service time per packet, microseconds: the feed
        // handler and the strategy together, from reading a packet to having
        // decided on it. Our system is a queue after the exchange's publisher
        // (Packets, Transactions and Queues, arXiv:2609.32848): it takes a
        // packet when the packet has arrived AND the previous one is done, so
        //   seen_i = max(visible_i + feed_delay, seen_{i-1}) + service.
        // Below the publisher period (7.5 us on CME NQ) a burst's train of
        // packets never waits and this adds `service` once; above it the
        // train piles up. 0 (the default) is the behaviour before it.
        void set_service_delay(int service_us)
        {
          ASSERTF(service_us >= 0,
                  boost::format("service time %d us is negative") % service_us);
          service_delay = service_us;
        }
        int get_service_delay() const noexcept { return service_delay; }

        // When the strategy had seen, and decided on, the record whose engine
        // time is `tx`: the market data it produces is released then, and an
        // order reacting to it leaves then. tx + feed_delay under the old
        // model, or for a record no longer remembered.
        uint64_t seen_time(uint64_t tx) const noexcept
        {
          const uint64_t feed_ns = uint64_t(feed_delay) * 1000;
          if (!timing_on() || tx == 0) return tx + feed_ns;
          auto it = vis_of_tx.find(tx);
          if (it == vis_of_tx.end())
          {
            // Not a record this book has seen lately (evicted, or stamped by
            // something else): the network hop and one service time, and say so
            // once -- a run full of these is not modelling the publisher.
            if (vis_misses++ == 0)
              std::cerr << "OB: seen_time: no record with transactTime " << tx
                        << "; falling back to it + feed + service (reported once)" << std::endl;
            return tx + feed_ns + uint64_t(service_delay) * 1000;
          }
          return it->second.seen;
        }

        // Release everything whose stamp has been reached. Called at the TOP of
        // market-data processing, before the new event touches the book, so a
        // subscriber never sees an update that is newer than the one it is
        // being handed.
        void drain_pub_q(uint64_t now) noexcept
        {
          if (pub_q.empty()) return;
          auto it = pub_q.begin();
          while (it != pub_q.end() && std::get<0>(*it) <= now)
          {
            std::get<1>(*it)->send(std::get<2>(*it), this);
            it = pub_q.erase(it);
          }
        }

        // Observers for tests: the inbound latency in force, and how much
        // market data is still waiting on it. Narrow accessors rather than
        // exposing the members, so nothing outside can perturb the queue.
        int get_feed_delay() const noexcept { return feed_delay; }
        size_t pub_q_size() const noexcept { return pub_q.size(); }

        void set_feed_delay(int feed_us)
        {
          ASSERTF(feed_us >= 0,
                  boost::format("feed latency %d us is negative: data cannot "
                                "arrive before it happened") % feed_us);
          feed_delay = feed_us;
        }

        void
        set_print_stats(const std::string &_stats_fname)
        {
          stats_fname = _stats_fname;
          print_stats = true;
        }

        void set_handler(const actors::msg::Set *m)
        {
          SNGH;
          if (m->varname == "set_print_stats")
          {
            set_print_stats(std::any_cast<std::string>(m->value));
          }
          else if (m->varname == "debug")
          {
            debug = true;
          }
          else if (m->varname == "printbook")
          {
            debug_print_book_(5);
          }
          else
            SNGH;
        }

      private:
        // Is the instrument matching right now? Fed by l3_sst records. The
        // no-cross invariant only holds while it is true: an exchange that is
        // not matching will happily hold a crossed book.
        //
        // Defaults to true so a session with no status message still enforces
        // the invariant -- the point of it is to catch our own reconstruction
        // bugs, and silence should not switch it off.
        //
        // Except when the first record falls in CME's daily break, 17:00-18:00
        // ET: then the market is in pre-open (or closed) and CME only sends a
        // status message when the status CHANGES, so a recording that starts
        // there may never see the PreOpen that is already in force. Pre-open
        // books legitimately cross, so matching starts false and waits for CME
        // to change the status (data_handler, first_record_seen).
        bool matching = true;
        bool first_record_seen = false;

        // MDP3 SecurityTradingStatus. 17 ReadyToTrade is the only one that
        // matches; 2 TradingHalt, 4 Close, 15 NewPriceIndication, 18
        // NotAvailableForTrading, 21 PreOpen, 24 PreCross, 25 Cross and 26
        // PostClose all accept orders without crossing them off.
        static bool is_matching_status(uint8_t s) { return s == 17; }

        int delay = 1000;        // micros -- OUTBOUND: us -> exchange
        int cancel_delay = -1;   // micros; -1 = same as delay
        // INBOUND: exchange -> us. Market data is held in pub_q for this long in
        // MARKET time before subscribers see it. 0 (the default) publishes
        // immediately and is bit-identical to the path that existed before.
        //
        // Without it the model is asymmetric in a way that invalidates any
        // latency arm: a light saw the book instantly and acted at `delay`, so
        // the gap between its place and its cancel was set by events it saw with
        // no delay and survived the latency intact. Raising `delay` is not a
        // substitute -- that makes the light act later on FRESH data, and it has
        // to act later on STALE data.
        int feed_delay = 1;      // micros -- INBOUND: exchange -> us. Default 1: with 0 our fill can reach the light ahead of older market data (OwnFillOrderTest); 0 is still allowed
        // See set_feed_clock. TRANSACT here; the replay simulator sets SENDING.
        FeedClock feed_clock = FeedClock::TRANSACT;
        int service_delay = 0;   // micros -- our system per packet, see set_service_delay
        // The new timing model is on: a replay clock or a service time. Off,
        // every path is the one that existed before.
        bool timing_on() const noexcept
        {
          return feed_clock != FeedClock::TRANSACT || service_delay > 0;
        }
        uint64_t last_seen = 0;  // when our system finished the previous packet
        uint64_t last_pkt = 0;   // that packet's key: its sendingTime, or its transactTime
        // A sendingTime this far after its transactTime is a bad stamp (or a
        // recovery / snapshot record replaying old state), not publisher lag:
        // the paper's worst NQ tail is ~15 ms. Used as the engine time instead.
        static constexpr uint64_t MAX_PUB_LAG_NS = 1000ULL * 1000 * 1000;   // 1 s
        // engine time -> visible time of the records seen lately, for
        // visible_time(). Bounded: the oldest engine times are forgotten first.
        // A strategy stamps an order with the engine time of the record that
        // prompted it, and acts within milliseconds, so 64k transactions back
        // is far more than a lookup ever needs.
        static constexpr size_t VIS_KEEP = 1u << 16;
        struct Seen { uint64_t vis, seen; };
        std::unordered_map<uint64_t, Seen> vis_of_tx;
        std::deque<uint64_t> vis_order;
        mutable uint64_t vis_misses = 0;
        void note_visible(uint64_t tx, uint64_t send, bool recovery = false) noexcept
        {
          if (tx == 0) return;
          // SENDING: the publisher's time, never before it happened, and not a
          // stamp too far after it (see MAX_PUB_LAG_NS) or a recovery record's.
          // TRANSACT with a service time: the engine's time.
          const bool use_send = feed_clock == FeedClock::SENDING && !recovery &&
                                send > tx && send - tx <= MAX_PUB_LAG_NS;
          const uint64_t vis = use_send ? send : tx;
          const uint64_t arrive = vis + uint64_t(feed_delay) * 1000;
          // Our system is charged ONCE PER PACKET, not per record: the records
          // of one packet (one sendingTime) are read together. Without a send
          // time the transaction is the packet.
          const uint64_t pkt = use_send ? send : tx;
          uint64_t seen;
          if (pkt == last_pkt && last_pkt != 0)
            seen = std::max(arrive, last_seen);          // same packet: already paid
          else
            seen = std::max(arrive, last_seen) + uint64_t(service_delay) * 1000;
          last_pkt = pkt;
          last_seen = seen;
          auto [it, fresh] = vis_of_tx.try_emplace(tx, Seen{vis, seen});
          if (!fresh)
          {
            // A transaction spread over several packets: the strategy has the
            // whole of it only once its last packet is out, read and handled.
            if (vis > it->second.vis) it->second.vis = vis;
            if (seen > it->second.seen) it->second.seen = seen;
            return;
          }
          vis_order.push_back(tx);
          if (vis_order.size() > VIS_KEEP)
          {
            vis_of_tx.erase(vis_order.front());
            vis_order.pop_front();
          }
        }
        // Stamp of the market-data record currently being processed. Fills and
        // cancel-acks are generated BY that record, so this is when they
        // happened at the engine; the return-path publisher adds feed_delay.
        uint64_t last_processed_ts = 0;
        // THIS book's return path for fills and cancel-acks. A member, not the
        // static hook it started as: one OB per instrument means a static one
        // publishes every book's fills through whichever book was constructed
        // last -- and dereferences it after it is gone.
        // Spelled out rather than frame::ob::Order::ret_path_t, which it is an
        // alias of: OB.hpp does not include Order.hpp and does not need to.
        std::function<void(actors::Actor *, actors::Message *)> ret_path_ =
            [this](actors::Actor *to, actors::Message *m) {
              publish_delayed(to, m, last_processed_ts);
            };
        std::list<
            std::tuple<uint64_t,          // release stamp, market time, epoch ns
                       actors::Actor *,   // subscriber
                       actors::Message *>>
            pub_q;
        uint32_t exec_orders_not_found = 0;
        uint32_t volume_executed = 0;
        std::list<
            std::tuple<
                boost::intrusive_ptr<const mda::msg::data_pay_load>,
                actors::Actor *>>
            del_q;
        std::vector<boost::intrusive_ptr<const mda::msg::data_pay_load>> crossed_data;
        boost::circular_buffer<boost::intrusive_ptr<const mda::msg::data_pay_load>> recent_dat;
        boost::circular_buffer<boost::intrusive_ptr<const mda::msg::data_pay_load>> recent_tx;

        int theta =0; // the last trade
        int num_trad = 0;
        int last_tx_px = 0;
        boost::circular_buffer<int> tx_px_3;
        boost::circular_buffer<int> tx_px_5;
        boost::circular_buffer<int> tx_px_10;
        boost::circular_buffer<int> tx_px_15;
        boost::circular_buffer<int> tx_px_20;
        boost::circular_buffer<int> tx_px_25;
        boost::circular_buffer<int> tx_px_30;
        boost::circular_buffer<int> tx_px_50;
        boost::circular_buffer<int> tx_px_100;
        boost::circular_buffer<int> tx_px_200;
        boost::circular_buffer<int> tx_px_500;

        boost::circular_buffer<int> tx_sz_3;
        boost::circular_buffer<int> tx_sz_5;
        boost::circular_buffer<int> tx_sz_10;
        boost::circular_buffer<int> tx_sz_15;
        boost::circular_buffer<int> tx_sz_20;
        boost::circular_buffer<int> tx_sz_25;
        boost::circular_buffer<int> tx_sz_30;
        boost::circular_buffer<int> tx_sz_50;
        boost::circular_buffer<int> tx_sz_100;
        boost::circular_buffer<int> tx_sz_200;
        boost::circular_buffer<int> tx_sz_500;

        void clear();
        void add(
            uint64_t tx_time,
            unsigned long long id,
            en::bs side, int px, int sz,
            actors::Actor *sender, en::ot ot,
            int owner, uint64_t exordid,
            en::x venue
            ) noexcept;
        void mod(
            actors::Actor *sender,
            uint64_t tx_time,
            unsigned long long id,
            en::mt modtyp,
            en::bs side,
            int px,
            int sz,
            int disp_sz,
            en::x mkt,
            uint64_t exordid) noexcept;
        void do_canc(frame::ob::OrderQ *q,
                     frame::ob::Order *o,
                     int32_t px,
                     int32_t sz,
                     int32_t dispsz,
                     en::mt modtyp,
                     en::x mkt) noexcept;

        void fill(OrderQ *q, Order *s, int sz, int px, uint64_t) noexcept;
        void resolve_crosses() noexcept;
        void uncross(en::bs side, int px, en::x venue, uint64_t txtim) noexcept;
        void notifybbbosubs(
                            uint64_t tx_time,
                            en::bs side, 
                            en::x venue);
        void process_market_data(boost::intrusive_ptr<const mda::msg::data_pay_load>, actors::Actor *);
        void process_message(const actors::Message*) noexcept override;
        void process_add_or_mod(boost::intrusive_ptr<const mda::msg::data_pay_load>, actors::Actor *) noexcept;
        void debug_print_book(unsigned long long id, uint64_t tim, char msg, en::mt typ,
                              en::bs side, int px, int sz);
        void process_q(const mda::msg::data_pay_load *);
        void debug_print_book_(int nlevels);
        void debug_print_book_mbp();
        void end() override;
        void check_bbbo();
        void cross_check(boost::intrusive_ptr<const mda::msg::data_pay_load>);
        std::size_t index_of_darr(
            const double[], std::size_t,
            double) const noexcept;

        void index_of_darr_test() const;

        void check_handler(const frame::ob::msg::CheckBook *) noexcept;
        void check_sim_handler(const frame::ob::msg::CheckSim *) noexcept;
        void data_handler(const frame::mda::msg::Data *) noexcept;
        void start_handler(const actors::msg::Start *) noexcept;
        void shutdown_handler(const actors::msg::Shutdown *) noexcept;
        void get_handler(const frame::cons::msg::Get *) noexcept;

      public:
        const char* get_name() const override { return name; }
      };
    }
  }
}
