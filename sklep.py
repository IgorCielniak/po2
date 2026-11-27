from flask import Flask

app = Flask(__name__)


@app.route("/")
def strona_glowna():
    return (
        "<h1>Asystent Sklepu</h1>"
        "<p>Użyj kalkulatora rabatu, wpisując adres "
        "/rabat/&lt;cena&gt;/&lt;procent&gt;, "
        "na przykład /rabat/200/25.</p>"
    )


@app.route("/rabat/<int:cena>/<int:procent>")
def kalkulator_rabatu(cena, procent):
    cena_po_rabacie = cena * (1 - procent / 100)
    return (
        f"Cena bazowa: {cena} zł. "
        f"Po rabacie {procent}% płacisz: {cena_po_rabacie} zł."
    )


@app.route("/info")
def info():
    return f"Wartość zmiennej __name__ wewnątrz pliku sklep.py wynosi: {__name__}"


if __name__ == "__main__":
    app.run(debug=True)
