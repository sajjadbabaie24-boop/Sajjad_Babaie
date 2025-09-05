from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "dev"  # برای پیام‌های کوتاه (فلش)

# صفحه‌ی اصلی
@app.route("/")
def home():
    return render_template("index.html", title="خانه")

# درباره
@app.route("/about")
def about():
    return render_template("about.html", title="درباره")

# تماس (نمایش فرم + گرفتن اطلاعات)
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "")
        message = request.form.get("message", "")
        # اینجا فعلاً فقط پیام موفقیت می‌دهیم
        flash(f"پیام دریافت شد، {name}!")
        return redirect(url_for("contact"))
    return render_template("contact.html", title="تماس")

if __name__ == "__main__":
    app.run(debug=True)
