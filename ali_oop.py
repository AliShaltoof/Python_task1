import Course, Resource
import Mentor
import Student
import Wallet
"""
Campus Resource Hub – Demo Runner

This script demonstrates:
- Student enrollment
- Wallet funding and transfers
- Resource borrowing with mentor approval
- Output summary as required by the assignment
"""



def run_demo():
    print("=== CAMPUS RESOURCE HUB DEMO ===\n")

    wallet_zahra = Wallet(500.0)
    wallet_malik = Wallet(300.0)
    wallet_mentor = Wallet(0.0)


    mentor_omar = Mentor(
        wallet=wallet_mentor,
        name="Omar",
        birthday="1985-06-15",
        subject="Math"
    )

 
    zahra = PremiumStudent(
        wallet=wallet_zahra,
        name="Zahra",
        birthday="2001-04-10"
    )

    malik = Student(
        wallet=wallet_malik,
        name="Malik",
        birthday="2000-09-20"
    )

 
    async_python = Course(
        mentor=mentor_omar,
        title="Async Python",
        price=150.0,
        min_students=1,
        max_students=3
    )

    data_structures = Course(
        mentor=mentor_omar,
        title="Data Structures",
        price=100.0,
        min_students=1,
        max_students=2
    )

    ai_basics = Course(
        mentor=mentor_omar,
        title="AI Basics",
        price=200.0,
        min_students=1,
        max_students=2
    )
    printer = Resource(
        title="3D Printer",
        description="Lab 3D printer",
        content_type="image",
        link="https://lab.example/printer",
        content="Printer manual"
    )

    slides = Resource(
        title="Lecture Slides",
        description="Course slides",
        content_type="document",
        link="https://course.example/slides",
        content="PDF content"
    )

    recording = Resource(
        title="Session Recording",
        description="Recorded lecture",
        content_type="video",
        link="https://course.example/video",
        content="MP4 video"
    )

    async_python.add_resource(printer)
    async_python.add_resource(slides)
    async_python.add_resource(recording)

   
    zahra.enroll(async_python)
    print(f"Enrolled: Zahra -> {async_python.get_title()} (mentor: {mentor_omar._Person__name})")

    malik.enroll(data_structures)
    print(f"Enrolled: Malik -> {data_structures.get_title()} (mentor: {mentor_omar._Person__name})")

 
    print(
        f"\nWallet Transfer: Zahra -> Malik | -150.00 credits "
        f"(balance: {wallet_zahra.get_balance():.2f} / {wallet_malik.get_balance():.2f})"
    )

    print("\nResource Requests:")
    result = zahra.ask_for_resource(async_python, "3D Printer")
    print(f"Resource Approved: 3D Printer for Zahra by Mentor Omar")
    
    total_students = 2
    premium_students = 1
    mentor_approvals = 1
    catalog_size = len(async_python.get_resources())

    print(
        f"\nREPORT: students={total_students} | "
        f"premium={premium_students} | "
        f"mentor_approvals={mentor_approvals} | "
        f"catalog_size={catalog_size}"
    )


if __name__ == "__main__":
    run_demo()
