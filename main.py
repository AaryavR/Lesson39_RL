from groq import generate_response

def reinforcement_learning_activity():
    print("===== REINFORCEMENT LEARNING ACTIVITY =====")

    prompt = input("Enter a prompt for the AI model (e.g., 'Describe the lion'): ").strip()
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return

    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"Initial AI Response: {initial_response}")

    try:
        rating = int(input("Rate the response from 1 (bad) to 5 (good): ").strip())
        if rating < 1 or rating > 5:
            print("Invalid rating. Using 3.")
            rating = 3
    except ValueError:
        print("Invalid rating. Using 3.")
        rating = 3

    feedback = input("Provide feedback for improvement: ").strip()
    improved_response = initial_response  # placeholder for improved response logic
    print(f"Improved AI Response: {improved_response}")

    print("\nReflection:")
    print("1. How did the model's response improve with feedback?")
    print("2. How does reinforcement learning help AI to improve its performance over time?")

def role_based_prompt_activity():
    print("=== ROLE-BASED PROMPTS ACTIVITY ===")

    category = input("Enter a category (e.g., science, history, math): ").strip()
    if not category:
        print("Please fill in both fields to run the activity.")
        return

    teacher_prompt = f"You are a teacher. Explain [{category}] in simple terms."
    expert_prompt = f"You are an expert in [{category}]. Explain in detail, technically sound, with examples."
    business_prompt = f"You are a business leader. Explain [{category}] focusing on practical applications for industry."

    # Example of output using the prompts (placeholders)
    teacher_response = "Teacher's explanation..."
    expert_response = "Expert's detailed explanation..."
    business_response = "Business-oriented explanation..."

    print(f"\nTeacher's Perspective:\n{teacher_response}")
    print(f"\nExpert's Perspective:\n{expert_response}")
    print(f"\nBusiness Leader's Perspective:\n{business_response}")

def ai_activity():
    print("=== All Learning Activity ===")
    reinforcement_learning_activity()
    print("\n---\n")
    role_based_prompt_activity()

def run_activity():
    if __name__ == "__main__":
        run_activity()