from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from datetime import datetime
import ast
import operator

app = Flask(__name__)
CORS(app)

CREATOR = "Afif Ahsan"

def solve_math(expression):
    ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg
    }

    try:
        tree = ast.parse(expression, mode="eval")

        def calc(node):
            if isinstance(node, ast.Expression):
                return calc(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value
            if isinstance(node, ast.BinOp) and type(node.op) in ops:
                a, b = calc(node.left), calc(node.right)
                if isinstance(node.op, ast.Pow) and abs(b) > 10:
                    raise ValueError()
                return ops[type(node.op)](a, b)
            if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
                return ops[type(node.op)](calc(node.operand))
            raise ValueError()

        result = calc(tree)
        if abs(result) > 10**100:
            return None
        return str(result)
    except Exception:
        return None


KNOWLEDGE = {
    # Bangladesh
    "capital of bangladesh": "The capital of Bangladesh is Dhaka.",
    "বাংলাদেশের রাজধানী": "বাংলাদেশের রাজধানী ঢাকা।",
    "president of bangladesh": "বাংলাদেশের রাষ্ট্রপতির বর্তমান তথ্য সময়ের সঙ্গে পরিবর্তিত হতে পারে।",
    "national animal of bangladesh": "The national animal of Bangladesh is the Royal Bengal Tiger.",
    "national bird of bangladesh": "The national bird is the Oriental Magpie-Robin, known as Doyel.",
    "national flower of bangladesh": "The national flower is the Water Lily, called Shapla.",
    "national fruit of bangladesh": "The national fruit is Jackfruit.",
    "independence day of bangladesh": "Bangladesh celebrates Independence Day on 26 March.",
    "victory day of bangladesh": "Bangladesh celebrates Victory Day on 16 December.",
    "language movement": "The Bengali Language Movement took place in 1952.",
    "বাংলাদেশের জাতীয় ফুল": "বাংলাদেশের জাতীয় ফুল শাপলা।",
    "বাংলাদেশের জাতীয় ফল": "বাংলাদেশের জাতীয় ফল কাঁঠাল।",

    # World geography
    "capital of india": "The capital of India is New Delhi.",
    "capital of pakistan": "The capital of Pakistan is Islamabad.",
    "capital of japan": "The capital of Japan is Tokyo.",
    "capital of china": "The capital of China is Beijing.",
    "capital of france": "The capital of France is Paris.",
    "capital of italy": "The capital of Italy is Rome.",
    "capital of australia": "The capital of Australia is Canberra.",
    "capital of usa": "The capital of the United States is Washington, D.C.",
    "largest ocean": "The Pacific Ocean is the largest ocean on Earth.",
    "largest continent": "Asia is the largest continent.",
    "smallest continent": "Australia is the smallest continent.",
    "highest mountain": "Mount Everest is the highest mountain above sea level.",
    "longest river": "The Nile is traditionally regarded as the world's longest river.",

    # Science
    "what is gravity": "Gravity is the force of attraction between objects with mass.",
    "what is photosynthesis": "Photosynthesis is the process plants use to make food using sunlight.",
    "what is water": "Water is a compound made of hydrogen and oxygen: H2O.",
    "chemical formula of water": "The chemical formula of water is H2O.",
    "what is oxygen": "Oxygen is a chemical element essential for most life on Earth.",
    "what is electricity": "Electricity involves the presence and movement of electric charge.",
    "speed of light": "Light travels in a vacuum at about 299,792 kilometres per second.",
    "what is atom": "An atom is the basic unit of a chemical element.",
    "human heart": "The human heart pumps blood around the body.",
    "how many planets": "There are eight recognised planets in our Solar System.",
    "red planet": "Mars is known as the Red Planet.",
    "largest planet": "Jupiter is the largest planet in our Solar System.",
    "closest planet to sun": "Mercury is the closest planet to the Sun.",
    "what is dna": "DNA carries genetic information in living organisms.",

    # Computer and programming
    "what is computer": "A computer is an electronic device that processes information.",
    "what is python": "Python is a popular, beginner-friendly programming language.",
    "what is html": "HTML is used to structure content on web pages.",
    "what is css": "CSS is used to style web pages.",
    "what is javascript": "JavaScript is a programming language used widely on websites.",
    "what is ai": "Artificial Intelligence is technology that performs tasks associated with human intelligence.",
    "what is machine learning": "Machine learning allows computers to learn patterns from data.",
    "what is internet": "The Internet is a worldwide network of connected computer systems.",
    "what is website": "A website is a collection of related web pages.",
    "what is algorithm": "An algorithm is a step-by-step method for solving a problem.",
    "what is ram": "RAM is temporary working memory used by a computer.",
    "what is cpu": "The CPU processes instructions and performs calculations.",

    # Football
    "who is messi": "Lionel Messi is an Argentine footballer who has played for Barcelona, PSG and Inter Miami.",
    "who is lionel messi": "Lionel Messi is an Argentine football legend and 2022 FIFA World Cup winner.",
    "who is ronaldo": "Cristiano Ronaldo is a Portuguese footballer.",
    "who is cristiano ronaldo": "Cristiano Ronaldo is a Portuguese football star.",
    "who is mbappe": "Kylian Mbappe is a French footballer who plays for Real Madrid.",
    "who is kylian mbappe": "Kylian Mbappe is a French footballer and 2018 World Cup winner.",
    "who is neymar": "Neymar is a Brazilian footballer.",
    "who is maradona": "Diego Maradona was an Argentine football legend.",
    "who is pele": "Pele was a legendary Brazilian footballer.",
    "what is fifa": "FIFA is the international governing body of association football.",
    "what is offside": "Offside is a football rule about a player's position when a teammate plays the ball.",
    "how many players in football": "A football team has 11 players on the field, including the goalkeeper.",

    # Formula One
    "who is max verstappen": "Max Verstappen is a Dutch Formula One driver and multiple-time world champion.",
    "who is lewis hamilton": "Lewis Hamilton is a British Formula One driver and seven-time world champion.",
    "what is formula one": "Formula One is the highest class of international single-seater motor racing.",
    "what is f1": "F1 means Formula One, an international motor racing championship.",
    "what is red bull racing": "Red Bull Racing is a Formula One team.",
    "what is mercedes f1": "Mercedes is a Formula One racing team.",
    "what is pole position": "Pole position is the first starting place on the grid.",
    "what is pit stop": "A pit stop is when a racing car enters the pit lane for service.",

    # General knowledge
    "who invented telephone": "Alexander Graham Bell is widely credited with inventing the practical telephone.",
    "who invented light bulb": "Thomas Edison helped develop a practical, commercially successful electric light bulb.",
    "how many days in a week": "There are seven days in a week.",
    "how many months in a year": "There are twelve months in a year.",
    "how many hours in a day": "There are 24 hours in a day.",
    "what is solar system": "The Solar System consists of the Sun and the objects that orbit it.",
    "what is moon": "The Moon is Earth's natural satellite.",
    "what is sun": "The Sun is the star at the centre of our Solar System."
}


def get_reply(text):
    msg = text.lower().strip()
    msg = msg.rstrip(" ?.!")

    if msg in ["hello", "hi", "hey", "হ্যালো", "হাই"]:
        return "Hello! Welcome to NEXORA AI."

    if "who created you" in msg or "তোমাকে কে তৈরি" in msg:
        return f"I was created by {CREATOR}, Founder of NEXORA."

    if "your name" in msg or "তোমার নাম" in msg:
        return "My name is NEXORA AI."

    if "time" in msg or "সময়" in msg or "সময়" in msg:
        return "Current time: " + datetime.now().strftime("%I:%M %p")

    if "date" in msg or "তারিখ" in msg:
        return "Today's date: " + datetime.now().strftime("%d-%m-%Y")

    if "how are you" in msg or "কেমন আছ" in msg:
        return "আমি ভালো আছি! তোমাকে কীভাবে সাহায্য করতে পারি?"

    if "thank" in msg or "ধন্যবাদ" in msg:
        return "তোমাকে স্বাগতম!"

    if msg in ["bye", "goodbye", "বিদায়", "বিদায়"]:
        return "Goodbye! See you again."

    expression = msg.replace("×", "*").replace("÷", "/").replace(" ", "")
    if expression and all(c in "0123456789.+-*/()% " for c in expression):
        answer = solve_math(expression)
        if answer is not None:
            return "Answer: " + answer

    for question, answer in KNOWLEDGE.items():
        if question in msg:
            return answer

    return "আমি NEXORA AI। এই বিষয়ে আমার Knowledge Base-এ এখনো তথ্য নেই।"


@app.route("/")
def home():
return send_file(app.root_path + "/index.html")
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"reply": "Please enter a message."}), 400

    return jsonify({"reply": get_reply(message)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
