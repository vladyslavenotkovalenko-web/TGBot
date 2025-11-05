from utils.logger import log_user_action


class UserStateManager:
    def __init__(self):
        self.states = {}

    def set_state(self, user_id, state_data):
        self.states[user_id] = state_data
        log_user_action(user_id, "STATE_SET", str(state_data))

    def get_state(self, user_id):
        return self.states.get(user_id, {})

    def clear_state(self, user_id):
        if user_id in self.states:
            del self.states[user_id]
            log_user_action(user_id, "STATE_CLEARED")

    def update_state(self, user_id, **kwargs):
        state = self.get_state(user_id)
        state.update(kwargs)
        self.set_state(user_id, state)


state_manager = UserStateManager()