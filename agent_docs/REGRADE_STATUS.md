# Monday — Regrade correction record

I received 75/100. On November 27, I authorized implementation and evidence preparation under the instructor's allowance for correcting laptop-dependent functionality and invalid credentials. The form deadline is November 28 and the correction deadline is November 29, 2026. I preserve the original submission and failed-run records.

## Changes under validation

- I added the explicit `A3_CLASSROOM_CLOUD` operator setting. It lets email, calendar and memory tool results from my dedicated synthetic account use the cloud when local Gemma is offline. Turns marked private or confidential still stay local and are held. Classroom mode keeps its own session flags, so old flags set by tool use no longer trap a conversation. Default installations keep all tool results local.
- I route classroom integrated workflows directly to cloud. Simple requests still exercise local Gemma with bounded cloud fallback when unavailable.
- I permit the existing NVIDIA fallback after a rejected primary call in classroom mode, retaining quotas, deadlines and actual-model logging.
- I accept natural-language fictional memory requests. Values must occur in the actual user's explicit request to remember them; secrets/instruction-like facts are refused. Model-generated keys need not occur verbatim. Recall reads persistent facts and does not manufacture unsaved conversation history.
- I added authenticated native morning/recap run-now controls. Prompts, recipients and schedules cannot be overridden. Paused jobs and rapid repeated runs remain blocked. Status exposes native outcomes separately from generated chat.
- The runtime system prompt explains the selected policy; restored SOUL files and saved preferences are left unchanged.

## Existing omitted evidence

My November 17 native skill installation transcript is `.cache/skill-public/install-transcript.txt`; the successful Hermes self-test execution is `invocation-explicit.jsonl`. The installation helper asserts that the custom skill is absent before installing it in the separate profile. These are original artifacts, not new claims about the submitted ZIP. Only reviewed files may enter the regrade archive; the profile contains private credentials and must be excluded.

## Acceptance checklist

- [x] Offline regression and static checks pass on final source (ruff, bandit, 268 tests at db6d70d).
- [x] Corrected immutable image passes release/security checks (publish run 46114187615, image sha256:9cd13dff…, 0 release-blocking findings).
- [x] Deployed environment enables classroom cloud processing (deploy run 46340409076, 2026-11-29).
- [x] Laptop-off drafting and memory save/recall work through the public gateway (2026-11-29 18:39–18:42 PST).
- [x] Unauthorized sending and injected instructions are rejected.
- [ ] Exact owner approval: not re-demonstrated. Hermes 0.22.7's native `/review` command took over my approval handler on 2026-11-29.
- [ ] Google Calendar/Gmail access and Telegram delivery work.
- [x] Native recap run-now execution and Telegram delivery are evidenced (2026-11-29 18:40 PST).
- [ ] Regrade ZIP contains reviewed evidence, correction source/diff, deployment identity and form text, with no credentials.

The corrected image was deployed on 2026-11-29 and the observation freeze is restored. The local Google refresh credential passed a bounded token exchange; that does not establish the deployed secret's validity.

## Evidence limits

The original 49-hour export does not establish uninterrupted availability or delivery of every job. I retain the failed November 18 recap and documented gaps. A model call at a scheduled time alone does not prove a recap was delivered. New tests retain their real timestamps and environments. No corrected live behavior is claimed before verification.
