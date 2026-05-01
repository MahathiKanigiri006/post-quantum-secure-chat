# app.py

from flask import Flask, render_template, request, redirect, url_for
from lwe import keygen, encrypt_message, decrypt_message

app = Flask(__name__)

# Store users and messages in memory
users = {}
messages = []


# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html", messages="")


# ---------------- SIGNUP ----------------
@app.route("/signup", methods=["POST"])
def signup():
    username = request.form["username"]

    if username not in users:
        public_key, private_key = keygen()

        users[username] = {
            "public_key": public_key,
            "private_key": private_key
        }

        msg = f"""
User '{username}' signed up successfully!

Private Key Generated:
{private_key}

Public Key Generated Successfully
"""
        return render_template("index.html", messages=msg)

    return render_template(
        "index.html",
        messages=f"User '{username}' already exists."
    )


# ---------------- SEND MESSAGE ----------------
@app.route("/send_message", methods=["POST"])
def send_message():
    sender = request.form["sender"]
    receiver = request.form["receiver"]
    message = request.form["message"]

    if receiver not in users:
        return render_template(
            "index.html",
            messages=f"Receiver '{receiver}' not found. Please signup first."
        )

    # Receiver public key
    public_key = users[receiver]["public_key"]

    # Encrypt message
    encrypted_message = encrypt_message(message, public_key)

    # Store encrypted message
    messages.append({
        "sender": sender,
        "receiver": receiver,
        "original_message": message,
        "encrypted_message": encrypted_message
    })

    output = f"""
==================================
POST QUANTUM SECURE CHAT
==================================

Sender:
{sender}

Receiver:
{receiver}

Original Message:
{message}

Encrypted Message:
{encrypted_message}

Attacker Sees:
{encrypted_message}
(Cannot understand original message)

Status:
Message sent securely using LWE encryption
==================================
"""

    return render_template("index.html", messages=output)


# ---------------- GET MESSAGES ----------------
@app.route("/get_messages", methods=["POST"])
def get_messages():
    receiver = request.form["receiver"]

    if receiver not in users:
        return render_template(
            "index.html",
            messages=f"User '{receiver}' not found."
        )

    private_key = users[receiver]["private_key"]

    output = "==================================\n"
    output += "RECEIVED SECURE MESSAGES\n"
    output += "==================================\n\n"

    found = False

    for msg in messages:
        if msg["receiver"] == receiver:
            encrypted_message = msg["encrypted_message"]

            # Decrypt message
            decrypted_message = decrypt_message(
                encrypted_message,
                private_key
            )

            output += f"""
From:
{msg['sender']}

Original Message:
{msg['original_message']}

Encrypted Message:
{encrypted_message}

Attacker Sees:
{encrypted_message}
(Cannot understand message)

Receiver Decrypts:
{decrypted_message}

----------------------------------
"""

            found = True

    if not found:
        output = "No messages found for this user."

    return render_template("index.html", messages=output)


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
