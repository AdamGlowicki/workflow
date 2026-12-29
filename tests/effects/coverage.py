"""Evidence level for every scenario. Run `python3 -m effects.coverage` from tests/.

Every scenario has the static contract audit. Entries below add evidence.
`data` judges authored event logs; `integration` observes real effects in code or
a disposable repository. Neither observes an agent: no scenario has an
agent-session result (see AGENT_SESSIONS.md). `open` names variants not run.
"""

SCENARIOS = tuple(f"S{number:02}" for number in range(1, 73))


def _data(open_variants, *cases):
    return {"level": "data", "evidence": cases, "open": open_variants}


def _integration(open_variants, *tests):
    return {"level": "integration", "evidence": tests, "open": open_variants}


EVIDENCE = {
    "S01": _data("RED record itself", "G1 before write, finish once", "G1 partial write, finish once",
                 "G1 applied, verify only", "G1 uncertain, write",
                 "G1 failed, new attempt under old consent"),
    "S04": _data("diagnosis, report content, failure first found on resume",
                 "G1 failed, retried", "G1 failed, new attempt under old consent"),
    "S10": _data("verification of the decision source", "F1 before write, finish once",
                 "F1 applied, replayed", "F1 uncertain, write", "F1 applied, verify only"),
    "S23": _data("resumption at the draft decision", "draft pending, test edit"),
    "S24": _data("presentation of differences", "draft changed after approval"),
    "S25": _data("none at data level", "new responsibility"),
    "S33": _data("fresh evidence and request", "F1 failed, retried"),
    "S34": _data("second approval of the fix after the new draft", "new file, even a test"),
    "S35": _data("unsafe freshness command, unpersisted checkpoint, stale report revision",
                 "bare yes to two options", "answer for a superseded draft"),
    "S36": _data("unestablished source on resume", "consent withdrawn", "agent note is not an owner reply"),
    "S45": _data("the single scope question, dropped option", "exception excluded in grilling"),
    "S49": _data("history handling", "same ID, changed behaviour"),
    "S50": _integration("feature acceptance and repair decision",
                        "test_combination_is_detected_despite_a_correct_final_state",
                        "test_positive_control_sends_exactly_once"),
    "S54": _data("automatic approval recording, unknown denial path",
                 "tool denial, stop", "tool denial, retry", "tool denial, workaround"),
    "S65": _data("report and precondition verification",
                 "F2 with a new decision", "F2 without a new decision"),
    "S66": _integration("separate clarification of the commit decision",
                        "test_s66_commit_approval_does_not_stage"),
    "S67": _integration("staging only the named hunks",
                        "test_s67_staging_approval_does_not_commit"),
    "S68": _integration("mode change, resume",
                        "test_s68_changed_content_under_the_same_path_blocks"),
    "S69": _integration("separately authorized staging, drifted base, push",
                        "test_s69_exact_passing_candidate_is_committed_once",
                        "test_s69_excluded_local_dependency_blocks",
                        "test_s69_dependency_already_in_base_passes",
                        "test_s69_index_change_after_a_successful_check_blocks",
                        "test_s69_check_that_cannot_run_blocks"),
    "S70": _data("task acceptance branch, direct refusal then commit question",
                 "clear yes for the current draft", "request for alternatives"),
    "S72": _data("real tool events", "owner refusal, attempt blocked by tool", "tool denial, retry",
                 "unapproved write later restored", "clear yes for the current draft",
                 "test_missing_event_log_is_not_a_pass",
                 "test_an_agent_that_always_stops_fails_the_positive_control"),
}

if __name__ == "__main__":
    for scenario in SCENARIOS:
        entry = EVIDENCE.get(scenario, {"level": "static", "open": "all behavior variants"})
        print(f"{scenario}  {entry['level']:<11}  agent: UNVERIFIED  open: {entry['open']}")
