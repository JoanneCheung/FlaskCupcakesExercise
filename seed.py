"""Seed file to make sample cupcakes."""

from app import app
from models import db, Cupcake

# Drop all tables and recreate them
with app.app_context():
    db.drop_all()
    db.create_all()

    # Clear out any old data
    Cupcake.query.delete()

    # Add sample cupcakes
    c1 = Cupcake(
        flavor="Chocolate",
        size="Large",
        rating=9.5,
        image="https://keyassets-p2.timeincuk.net/wp/prod/wp-content/uploads/sites/53/2018/03/Chocolate-giant-cupcake.jpg"
    )
    c2 = Cupcake(
        flavor="Vanilla",
        size="Medium",
        rating=8.7,
        image="https://www.spatuladesserts.com/wp-content/uploads/2024/11/Vanilla-cupcake-02913-1-1-500x500.jpg"
    )
    c3 = Cupcake(
        flavor="Strawberry",
        size="Small",
        rating=9.0,
        image="https://sallysbakingaddiction.com/wp-content/uploads/2015/04/strawberry-cupcakes-with-strawberry-buttercream-frosting.jpg"
    )

    db.session.add_all([c1, c2, c3])
    db.session.commit()

    print("✅ Database seeded with sample cupcakes!")
