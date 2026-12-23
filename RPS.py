from collections import defaultdict, deque
def player(prev_play, state={}):
    beat = {"R": "P", "P": "S", "S": "R"}
    if not prev_play:
        state.clear()
        state.update(ours=[], theirs=[], guesses=[], matches=[deque(maxlen=50) for _ in range(4)], counts=defaultdict(int), inputs=["R"])
    else:
        state["theirs"].append(prev_play)
        for i, guess in enumerate(state["guesses"]):
            state["matches"][i].append(int(guess == prev_play))
        state["inputs"].append(state["ours"][-1])
        state["counts"]["".join(state["inputs"][-2:])] += 1
    own, opp = state["ours"], state["theirs"]
    recent = ([""] + own)[-10:]
    freq = max(set(recent), key=recent.count) or "S"
    last = own[-1] if own else "R"
    next_own = max("RPS", key=lambda x: state["counts"][state["inputs"][-1] + x])
    guesses = [opp[-5] if len(opp) >= 5 else "R", beat[last], beat[freq], beat[next_own]]
    best = max(range(4), key=lambda i: sum(state["matches"][i]) / max(1, len(state["matches"][i])))
    state["guesses"] = guesses
    result = beat[guesses[best]]
    own.append(result)
    return result
