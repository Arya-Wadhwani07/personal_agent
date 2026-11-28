"""Human-triggered native jobs and bounded, content-free execution evidence."""

from datetime import UTC, datetime

from .state import PolicyError

VISIBLE = frozenset({"a3-morning", "a3-recap", "a3-content", "a3-alerts"})
RUNNABLE = frozenset({"a3-morning", "a3-recap"})


def status():
    from cron.jobs import list_jobs

    return [{
        "name": job["name"],
        "enabled": bool(job.get("enabled")),
        "state": job.get("state"),
        "next_run_at": job.get("next_run_at"),
        "last_run_at": job.get("last_run_at"),
        "last_status": job.get("last_status"),
        "delivery_failed": bool(job.get("last_delivery_error")),
        "delivery_unverified": bool(job.get("last_delivery_unverified")),
        "run_pending": bool(job.get("manual_run_at") or job.get("fire_claim") or job.get("run_claim")),
    } for job in list_jobs(include_disabled=True) if job.get("name") in VISIBLE]


def run_now(name):
    from cron.jobs import trigger_job

    if name not in RUNNABLE:
        raise PolicyError("Only the existing morning briefing and recap may be triggered")
    matches = [job for job in status() if job["name"] == name]
    if len(matches) != 1:
        raise PolicyError("Expected one configured schedule")
    job = matches[0]
    if not job["enabled"] or job["state"] in ("paused", "cancelled", "completed"):
        raise PolicyError("Schedule is paused or terminal; review its configuration")
    if job["run_pending"]:
        raise PolicyError("A run is already pending")
    if job["last_run_at"]:
        elapsed = (datetime.now(UTC) - datetime.fromisoformat(job["last_run_at"])).total_seconds()
        if elapsed < 300:
            raise PolicyError("Wait five minutes after the previous run")
    if trigger_job(name) is None:
        raise PolicyError("Schedule disappeared")
    return {"name": name, "status": "queued", "delivery": "Not yet confirmed; inspect schedule status and Telegram"}
