from datetime import datetime
class BaseEntry:
    def __init__(self, user_id, mood, comment):
        self.user_id = user_id
        self.mood = mood
        self.__comment = comment
    def get_info(self):
        return f"User: {self.user_id}, Mood: {self.mood}"
    @property
    def comment(self):
        return self.__comment
    @comment.setter
    def comment(self, comment):
        if comment is None:
            self.__comment = None
        elif len(comment) > 300:
            self.__comment = comment[:300]
        else:
            self.__comment = comment
class MoodEntry(BaseEntry):
    def __init__(self, user_id, mood, comment):
        created_at = datetime.now().isoformat()
        super().__init__(user_id, mood, comment)
        self.created_at = created_at
    def get_info(self):
        return f"User: {self.user_id}, Mood: {self.mood}, Comment: {self.comment}, Created_at: {self.created_at}"

