
import random
from textblob import TextBlob

class ChatBot:
    def __init__(self):
        self.stage = "ask_name"
        self.name = ""
        self.nickname = ""
        self.summary = {"Positive": 0, "Neutral": 0, "Negative": 0}
        self.used_topics = ["cricket", "remote work", "politics", "social media","coding"]
        self.used_questions = ["How do you feel about ", "What do you think about ", "What's your opinion on "]
        self.greetings= [ f"How are you feeling today {self.nickname}? ", f"Howdy {self.nickname}! How you doin'? ", f"What's up {self.nickname}?  ",f"How are things going {self.nickname}? "]

        self.topic_rounds = 0
        self.current_topic = ""
        self.chat = []  # Store chat history here

    def _get_sentiment(self, msg):
        sentiment = TextBlob(msg).sentiment.polarity
        if sentiment > 0.1:
            return "Positive"
        elif sentiment < -0.1:
            return "Negative"
        return "Neutral"

    def process(self, msg):
        msg = msg.strip()
        if self.stage == "ask_name":
            self.name = msg
            self.stage = "ask_nickname"
            return self._reply(f"Do you have a nickname {self.name}?")
        
        elif self.stage == "ask_nickname":
            if msg.lower() in ["no", "nah", "nope"]:
                self.nickname = self.name[:3] + "ster"
                self.stage = "greeting"
                return self._reply(f"Alright, I'll call you {self.nickname}! What's up?")
            else:
                self.stage = "get_nickname"
                return self._reply("What is your nickname?")
        
        elif self.stage == "get_nickname":
            self.nickname = msg
            self.stage = "greeting"
            return self._reply(f"Nice to meet you {self.nickname}!")

        elif self.stage == "greeting":
            self.stage = "analyze_feeling"
            return self._reply(random.choice(self.greetings))

        elif self.stage == "analyze_feeling":
            sentiment = self._get_sentiment(msg)
            self.summary[sentiment] += 1
            self.topic_rounds = 1
            self.stage = "ask_topic"
            self.current_topic = self.used_topics.pop()
            question = self.used_questions.pop()
            return self._reply(question + self.current_topic + "?")

        elif self.stage == "ask_topic":
            sentiment = self._get_sentiment(msg)
            self.summary[sentiment] += 1
            self.topic_rounds += 1
            if self.topic_rounds > 3:
                self.stage = "done"
                return self._reply(f"It was great talking to you {self.nickname}! Goodbye 👋")

            self.current_topic = self.used_topics.pop()
            question = self.used_questions.pop()
            return self._reply(question + self.current_topic + "?")

        elif self.stage == "done":
            return self._reply("We've already chatted! Hit Reset to start again.")

        return self._reply("Something went wrong...")

    def _reply(self, msg):
        self.chat.append(("Bot", msg))  # Append bot reply to the chat history
        return msg

    def get_chat(self):
        return self.chat  # Return the full chat history

    def get_summary(self):
        return self.summary  # Return sentiment summary
