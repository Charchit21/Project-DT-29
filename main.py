import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    [
        r"my name is (.*)",
        ["Hello %1, how are you today?",]
    ],
    [
        r"hi|hey|hello",
        ["Hello!", "Hey there!", "Hi!"]
    ],
    [
        r"what is your name?",
        ["I am a chatbot created to help you. You can call me Buddy!",]
    ],
    [
        r"how are you?",
        ["I'm doing great! How about you?",]
    ],
    [
        r"sorry (.*)",
        ["It's alright", "No problem at all.",]
    ],
    [
        r"i am (fine|good|ok|okay)",
        ["Glad to hear that! How can I help you today?",]
    ],
    [
        r"(.*) (location|city|live)?",
        ["I live in the digital world, but I'm hosted on a server in the cloud!",]
    ],
    [
        r"how is the weather in (.*)?",
        ["The weather in %1 is always interesting!", "I hope it's sunny in %1."]
    ],
    [
        r"who (.*) created you?",
        ["I was created using Python's NLTK library.",]
    ],
    [
        r"(.*) (sports|game)?",
        ["I'm a big fan of coding challenges! Do you like sports?",]
    ],
    [
        r"quit",
        ["Bye! Take care.", "It was nice talking to you. See you soon!"]
    ],
    [
        r"(.*)",
        ["That's interesting! Tell me more.", "I'm not sure I understand, but I'm listening."]
    ]
]

def chatbot():
    print("--- Buddy the Chatbot ---")
    print("Type 'quit' to end the conversation.")
    
   
    chat = Chat(pairs, reflections)
    
   
    chat.converse()

if __name__ == "__main__":
    chatbot()