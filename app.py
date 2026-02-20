from flask import Flask, render_template, request, redirect
import random

app = Flask(__name__)

# ---------------- Core Train Ticket System ---------------- #
class TrainTicketSystem:
    def __init__(self):
        self.total_seats = 50
        self.available_seats = 50
        self.waiting_list = []
        self.booked_tickets = {}
        self.base_price = 500

    def calculate_price(self, ticket_type):
        return self.base_price + 10 if ticket_type.lower() == "tatkal" else self.base_price

    def book_ticket(self, name, source, destination, ticket_type):
        pnr = random.randint(100000, 999999)
        price = self.calculate_price(ticket_type)

        if self.available_seats > 0:
            seat_no = self.total_seats - self.available_seats + 1
            self.available_seats -= 1
            status = "CONFIRMED"
        else:
            seat_no = None
            self.waiting_list.append(name)
            status = f"WAITING LIST {len(self.waiting_list)}"

        self.booked_tickets[pnr] = {
            "name": name,
            "source": source,
            "destination": destination,
            "type": ticket_type,
            "price": price,
            "seat_no": seat_no,
            "status": status
        }
        return pnr

    def get_ticket(self, pnr):
        return self.booked_tickets.get(pnr)

system = TrainTicketSystem()

# ---------------- Routes ---------------- #

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        # simple placeholder: in a real app we'd store or email this
        name = request.form.get("name")
        message = request.form.get("message")
        return render_template("contact.html", sent=True, name=name)
    return render_template("contact.html")

@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"]
    source = request.form["source"]
    destination = request.form["destination"]
    ticket_type = request.form["type"]

    pnr = system.book_ticket(name, source, destination, ticket_type)
    return render_template("ticket.html", pnr=pnr, ticket=system.get_ticket(pnr))

@app.route("/search", methods=["POST"])
def search():
    pnr = int(request.form["pnr"])
    ticket = system.get_ticket(pnr)
    return render_template("ticket.html", pnr=pnr, ticket=ticket)

if __name__ == "__main__":
    app.run(debug=True)
