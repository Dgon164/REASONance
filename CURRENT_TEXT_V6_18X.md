# CURRENT TEXT: Difference Engine v6.18x, the subroutines of deduce and the overlay
2026-12-10. This is the exact text in difference_engine_v6_18x.py. A change sent for the next version can be written against it.

How it stands:
- overlay() takes (engine, frame, actual). It does not take the closers.
- overlay() joins equal DEDUCED values of consecutive frames into one DEDUCED_SPAN line (v6.18, as sent).
- overlay() adds no confirmation and no evidence to a node.
- A due sighting that comes as expected is recorded as a sighting by rule 37x, in the main loop.
- A sighting stays due at every step after its last sighting (pending). Nothing is downgraded.
- A run of unobserved steps of one sighting is one UNOBSERVED_SPAN line. It closes when the sighting comes.
- pending_came() runs when a channel is made. It writes CAME_MOVED when the due sighting comes at another place.

## pending_came() and note_channel()

```python
def pending_came(engine, g, ch):
    """v6.18x change 47x: a sighting of this signature came on this node
    while a run of unobserved steps was open. The pending sighting has come.
    [Claude's] "Came" is read from the break step: the new channel has the
    signature of the sighting that was due. The frame is not searched."""
    if g['unobserved_start'] is None:
        return
    start = ch.span.start
    if g['unobserved_end'] == start:
        # The overlay counted this frame as an unobserved step. The sighting did
        # come in this frame, at another place. The step is taken out of the
        # run, and the move is written.
        g['unobserved_steps'] -= 1
        last = g['channel']
        e_last, e_new = extent(last.mechanism, engine.log), extent(ch.mechanism, engine.log)
        if e_last is not None and e_new is not None:
            expected_at = e_last[0] + (start - g['last'])
            log_record(engine.store, ch.id, 'CAME_MOVED',
                       {'due': last.id, 'expected_at': expected_at, 'came_at': e_new[0],
                        'moved_by': e_new[0] - expected_at}, start)
        if g['unobserved_steps'] > 0:
            g['unobserved_end'] = start - (g['second'] - g['first'])
    if g['unobserved_steps'] > 0:
        close_unobserved_span(engine, g)                   # the steps where it did not come
    else:
        g['unobserved_start'] = None
        g['unobserved_end'] = None


def note_channel(engine, hyp, ch):
    """A channel was made. The tables of its signature and of its node are brought up to date."""
    st = engine.store
    sig, start = ch.signature, ch.span.start
    if st.signature_group[sig]:
        st.signature_gaps[sig].add(start - st.signature_last[sig])
    st.signature_group[sig].append(ch)
    st.signature_last[sig] = start
    st.channel_root[ch.id] = hyp.id
    st.new_channels.append(ch)
    g = st.root_groups.get((hyp.id, sig))
    if g is None:
        st.root_groups[(hyp.id, sig)] = {'channel': ch, 'first': start, 'second': None, 'last': start,
                                         'gaps': set(), 'places': 1, 'det': None, 'off_step': False,
                                         # v6.17x change 45x: the open run of unobserved steps
                                         'unobserved_start': None, 'unobserved_end': None,
                                         'unobserved_steps': 0, 'unobserved_ch': None}
    else:
        pending_came(engine, g, ch)                        # v6.18x change 47x
        if start != g['last']:
            g['gaps'].add(start - g['last'])
            if g['second'] is None:
                g['second'] = start
            elif (start - g['last']) % (g['second'] - g['first']) != 0:
                g['off_step'] = True                   # v6.16x change 42p: this place is not on the step
            g['last'] = start
            g['places'] += 1
        g['channel'] = ch
```

## due_sightings(), rebuild_frame(), deduce()

```python
def due_sightings(engine, hyp, nxt):
    """The DETERMINISTIC sightings on this node that are due in the span
    `nxt`. Returns [(the last sighting, how far after it, in bits)].
    v6.15x change 39x: read from the record of each signature on this node.
    v6.16x change 42p (Turtle: "unobserved means still pending. not
    failed." and "it does not translate or limit the prediction"): a
    sighting stays due at every step after its last sighting, until it is
    seen. A sighting that came a whole number of steps after the one
    before it keeps the channel on its step."""
    st = engine.store
    out = []
    for sig in st.root_due.get(hyp.id, ()):
        g = st.root_groups[(hyp.id, sig)]
        if g['places'] < 2 or g['off_step']:
            continue
        step = g['second'] - g['first']
        ahead = nxt.start - g['last']
        if ahead > 0 and ahead % step == 0:
            out.append((g['det'], g['channel'], ahead))
    out.sort(key=lambda t: t[0])                           # the order of the full walk
    return [(ch, ahead) for _, ch, ahead in out]


def rebuild_frame(engine, hyp, span, sightings):
    """The frame decomposition rebuild: the node, XOR the sightings."""
    pred = bytearray(generate(hyp.structure, span, engine.log))
    for ch, step in sightings:
        if extent(ch.mechanism, engine.log) is None:
            x = generate(ch.mechanism, span, engine.log)                                   # no ends: continued
        else:
            x = generate(ch.mechanism, Span(span.start - step, span.length), engine.log)   # ends: written `step` bits later
        pred = bytearray(p ^ q for p, q in zip(pred, x))
    return bytes(pred)


def deduce(engine, frame):
    """The frame decomposition rebuild, at timestep +1."""
    nxt = Span(frame.span.start + frame.span.length, FRAME)
    contained = engine.store.contained                  # v6.15x change 39x: the table
    engine.expected = {}
    for h in engine.get_matching(frame):
        if h.id in contained:
            continue
        due = due_sightings(engine, h, nxt)
        engine.expected[h.id] = (nxt, rebuild_frame(engine, h, nxt, due), [c.id for c, _ in due])
```

## close_unobserved_span() and overlay()

```python
def close_unobserved_span(engine, g):
    """v6.17x change 45x: one line for a run of unobserved steps of one sighting."""
    log_record(engine.store, g['unobserved_ch'], 'UNOBSERVED_SPAN',
               {'start': g['unobserved_start'], 'end': g['unobserved_end'], 'steps': g['unobserved_steps']},
               g['unobserved_end'])
    g['unobserved_start'] = None
    g['unobserved_end'] = None


def overlay(engine, frame, actual):
    """The frame that came, laid over each expected frame. A bit comparison."""
    for hid, (span, pred, due) in engine.expected.items():
        if span != frame.span:
            continue
        absent = sum(1 for p, a in zip(pred, actual) if p == 1 and a == 0)
        extra = sum(1 for p, a in zip(pred, actual) if p == 0 and a == 1)
        engine.nav['expected_frames'] += 1
        if absent + extra == 0:
            engine.nav['expected_frames_exact'] += 1
        # v6.18, the sent text: replacing the immediate log_record for DEDUCED
        deduced_record = {
            'ones_expected': sum(pred),
            'sightings_due': due,
            'expected_but_absent': absent,
            'present_but_not_expected': extra
        }

        last = engine.last_deduced.get(hid)
        if last and last['record'] == deduced_record:
            # Extend the span
            last['end'] = frame.span.start
            last['steps'] += 1
        else:
            # Flush the previous span if it exists
            if last:
                log_record(engine.store, hid, 'DEDUCED_SPAN',
                           {**last['record'], 'start': last['start'], 'end': last['end'], 'steps': last['steps']},
                           last['end'])
            # Start a new span
            engine.last_deduced[hid] = {
                'record': deduced_record,
                'start': frame.span.start,
                'end': frame.span.start,
                'steps': 1
            }
        # (v6.16x change 42x wrote one UNOBSERVED line here for every such frame.)
        # handle_break() is not called here. The main loop's break step takes
        # what came, once. (An exact frame with a due sighting is recorded as
        # a sighting by rule 37x, in the main loop.)
        # v6.17x change 45x: the UNOBSERVED lines of one sighting are joined
        # into one span. A step where the sighting was due and the frame
        # diverged opens or extends the span. The span is closed and
        # written when the sighting is due and the frame comes as
        # expected. (The two counts of each frame are in the DEDUCED line.)
        for ch_id in due:
            g = engine.store.root_groups.get((hid, engine.store.channels[ch_id].signature))
            if g is None:
                continue
            if absent + extra:
                if g['unobserved_start'] is None:
                    g['unobserved_start'] = frame.span.start
                    g['unobserved_steps'] = 0
                g['unobserved_end'] = frame.span.start
                g['unobserved_steps'] += 1
                g['unobserved_ch'] = ch_id
            elif g['unobserved_start'] is not None:
                close_unobserved_span(engine, g)
```

## Engine.run(), the main loop

```python
    def run(self, bits):
        for frame in self.perceive(bits):
            active = self.get_matching(frame)
            contained = self.store.contained                # v6.15x change 39x: the table
            roots = [h for h in active if h.id not in contained]

            actual = self.log.read(frame.span)
            overlay(self, frame, actual)                 # v6.13 change 35: the bit comparison
            closers = [h for h in roots if peek(self, h, frame.span, actual)]

            # v6.12x change 34x [Claude's form of the sent change]: a standing
            # root always takes a break. A provisional root takes it only when
            # its residual has structure (the break is then an observed
            # unknown). When its residual has no structure it takes nothing
            # and stays provisional, and focus() runs on the frame.
            takers = []
            if not closers:
                for hyp in roots:
                    if hyp.status == Status.IN_COMPARISON:
                        X = detect_structure(residual(hyp.structure, frame.span, self.log), frame.span.start)
                        if X is None or not compresses(X, [frame.span]):
                            continue
                    takers.append(hyp)

            if closers:
                for hyp in closers:
                    navigate(self, hyp, frame.span, actual)
                    if hyp.status == Status.IN_COMPARISON and len(hyp.evidence) >= FLOOR:
                        hyp.status = Status.ACTIVE
                        log_record(self.store, hyp.id, 'REACHED_FLOOR', len(hyp.evidence), frame.span.start)

                # v6.14x change 37x [Claude's form of the sent change]: a root
                # whose expected frame held a due sighting, and whose expected
                # frame came exactly, records that sighting here too. (When no
                # root rebuilds the frame, the root takes the break below and
                # the sighting is recorded there, once.)
                closed = {h.id for h in closers}
                for hyp in roots:
                    exp = self.expected.get(hyp.id)
                    if hyp.id not in closed and exp and exp[0] == frame.span and exp[2] and exp[1] == actual:
                        handle_break(self, hyp, frame.span, actual)

            elif takers:
                for hyp in takers:
                    navigate(self, hyp, frame.span, actual)
                    R = residual(hyp.structure, frame.span, self.log)
                    handle_break(self, hyp, frame.span, actual, precomputed_residual=R)

            else:
                # No root takes the frame. Focus.
                T, covered = focus(self, frame.span)
                if isinstance(T, Placeholder):
                    self.store.waiting.append(T)
                    self.store.open_unknowns += 1               # v6.16x change 43x
                else:
                    ev = [sp for sp in self.frames if covered.start <= sp.start
                          and sp.start + sp.length <= covered.start + covered.length]
                    hid = self.new_hypothesis(T, ev)
                    new_hyp = self.store.hypotheses[hid]
                    if len(new_hyp.evidence) < FLOOR:
                        new_hyp.status = Status.IN_COMPARISON
                    elif new_hyp.status == Status.IN_COMPARISON:
                        new_hyp.status = Status.ACTIVE
                        log_record(self.store, hid, 'REACHED_FLOOR', len(new_hyp.evidence), frame.span.start)

                    for ph in self.store.waiting:
                        if ph.status == 'UNRESOLVED':
                            interrogate(self, ph, hid)

            reprocess_outputs(self, frame)
            evaluate_channels(self)
            compare_held_patterns(self, frame)
            deduce(self, frame)                          # v6.13 change 35: the rebuild at timestep +1

        # v6.18, the sent text: at the end of the stream, flush remaining DEDUCED spans
        for hid, last in self.last_deduced.items():
            log_record(self.store, hid, 'DEDUCED_SPAN',
                       {**last['record'], 'start': last['start'], 'end': last['end'], 'steps': last['steps']},
                       last['end'])

        # v6.17x change 45x: the spans that are still open are written when the stream ends
        for g in self.store.root_groups.values():
            if g['unobserved_start'] is not None:
                close_unobserved_span(self, g)

        # v6.15x change 39x: the count of every channel is read from its signature when the run ends
        for ch in self.store.channels.values():
            if ch.signature is not None:
                ch.observed_count = count_occurrences(self, ch)
        return compile_knowledge_tree(self.store), export_waiting_register(self.store)
```
