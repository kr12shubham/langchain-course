import os

from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def main():
    # Check if getting env variable values or not
    print(os.getenv("GOOGLE_API_KEY"))
    # OR
    print(os.environ.get("GOOGLE_API_KEY"))
    print("Hello from Langchain-course!!")


if __name__ == "__main__":
    main()
