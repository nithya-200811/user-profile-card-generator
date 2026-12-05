from flask import Flask, render_template, request

app = Flask(__name__)

profiles = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form.get('name')
        bio = request.form.get('bio')
        image = request.form.get('image')
        role = request.form.get('role')

        if not image:
            image = "https://cdn-icons-png.flaticon.com/512/149/149071.png"

        profiles.insert(0, {
            'name': name,
            'bio': bio,
            'image': image,
            'role': role
        })

    return render_template('index.html', profiles=profiles)

if __name__ == '__main__':
    app.run(debug=True)
