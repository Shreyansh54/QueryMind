from app.database import SessionLocal, engine
from app.models import Base, Employee, Department, Feedback

# create tables first
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Create departments
d1 = Department(name="Engineering")
d2 = Department(name="Marketing")

db.add_all([d1, d2])
db.commit()

# Create employees
e1 = Employee(name="Rahul", department_id=1)
e2 = Employee(name="Amit", department_id=2)

db.add_all([e1, e2])
db.commit()

# Create feedback
f1 = Feedback(employee_id=1, rating=4.5)
f2 = Feedback(employee_id=2, rating=3.2)

db.add_all([f1, f2])
db.commit()

db.close()

print("Sample data inserted successfully!")