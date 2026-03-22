# app.py
from flask import Flask, request, render_template_string
import openai

app = Flask(__name__)

# Buraya kendi OpenAI API keyini koy
openai.api_key = "API_KEYİNİ_BURAYA_YAZ"

html = """
<h2>🥗 Yapay Zeka Diyet Asistanı</h2>
<form method="post">
Hedefin (kilo verme/kas yapma/sağlıklı beslenme): <input name="goal"><br><br>
Tercihler / Alerjiler: <input name="details"><br><br>
<button type="submit">Plan Oluştur</button>
</form>

{% if result %}
<h3>Önerilen Günlük Plan:</h3>
<p>{{ result }}</p>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        goal = request.form["goal"]
        details = request.form["details"]

        prompt = f"""
        Kullanıcı hedefi: {goal}
        Detaylar: {details}
        Türk mutfağına uygun, dengeli ve kalori bilgili bir günlük yemek planı (kahvaltı/öğle/akşam) hazırla.
        """

        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

    return render_template_string(html, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)