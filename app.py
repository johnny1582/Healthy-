from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():

    african_meals = [
        {"name":"Ugali + Sukuma Wiki + Fish","benefit":"Protein and iron"},
        {"name":"Githeri + Avocado","benefit":"Fiber and vitamins"},
        {"name":"Matoke + Beef","benefit":"Energy"},
        {"name":"Pilau + Chicken","benefit":"Protein"},
        {"name":"Rice + Ndengu","benefit":"Healthy protein"},
        {"name":"Chapati + Beans","benefit":"Energy"},
        {"name":"Mukimo + Meat","benefit":"Balanced diet"},
        {"name":"Omena + Ugali","benefit":"Calcium"},
        {"name":"Millet Porridge","benefit":"Digestion"},
        {"name":"Cassava + Beans","benefit":"Energy"}
    ]

    modern_meals = [
        {"name":"Chicken Salad","benefit":"Muscle growth"},
        {"name":"Avocado Toast","benefit":"Healthy fats"},
        {"name":"Oatmeal Bowl","benefit":"Fiber"},
        {"name":"Smoothie Bowl","benefit":"Vitamins"},
        {"name":"Brown Rice + Chicken","benefit":"Protein"},
        {"name":"Tuna Salad","benefit":"Heart health"},
        {"name":"Greek Yogurt + Fruits","benefit":"Digestion"},
        {"name":"Vegetable Wrap","benefit":"Fiber"},
        {"name":"Protein Shake","benefit":"Workout recovery"},
        {"name":"Egg Sandwich","benefit":"Energy"}
    ]

    fruits = [
        "Bananas",
        "Mangoes",
        "Pineapple",
        "Watermelon",
        "Apples",
        "Oranges",
        "Pawpaw",
        "Grapes",
        "Kiwi",
        "Avocados"
    ]

    drinks = [
        "Lemon Water",
        "Ginger Tea",
        "Green Tea",
        "Coconut Water",
        "Banana Smoothie",
        "Avocado Smoothie",
        "Mango Smoothie",
        "Protein Shake",
        "Detox Water",
        "Hibiscus Tea"
    ]

    tips = [
        "Drink enough water daily",
        "Exercise 30 minutes daily",
        "Sleep 7-8 hours",
        "Reduce sugar intake",
        "Eat fruits daily",
        "Stretch every morning",
        "Walk regularly",
        "Eat balanced meals",
        "Avoid too much soda",
        "Rest your body properly"
    ]

    return render_template(
        'index.html',
        african_meals=african_meals,
        modern_meals=modern_meals,
        fruits=fruits,
        drinks=drinks,
        tips=tips
    )

if __name__ == '__main__':
    app.run(debug=True)