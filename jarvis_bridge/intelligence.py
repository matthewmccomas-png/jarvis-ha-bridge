
from datetime import datetime, timezone


class JarvisIntelligence:
    """Read-only analysis of Home Assistant entity states."""

    def __init__(self):
        self.previous_states = {}

    def analyze(self, entities):
        observations = []
        current_states = {}

        for entity in entities:
            entity_id = entity.get("entity_id")
            state = entity.get("state")

            if not entity_id:
                continue

            current_states[entity_id] = state

            if entity_id in self.previous_states:
                old_state = self.previous_states[entity_id]

                if old_state != state:
                    observations.append({
                        "entity_id": entity_id,
                        "previous": old_state,
                        "current": state,
                        "observed_at": datetime.now(
                            timezone.utc
                        ).isoformat(),
                    })

        self.previous_states = current_states

        return {
            "entities_monitored": len(current_states),
            "changes_detected": len(observations),
            "observations": observations,
        }
