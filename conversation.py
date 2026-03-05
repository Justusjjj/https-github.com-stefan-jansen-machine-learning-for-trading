#!/usr/bin/env python3
"""
A simple conversation interface that demonstrates basic conversational AI concepts.
This script allows for interactive dialogue with contextual awareness.
"""

import sys
from datetime import datetime


class ConversationAgent:
    """A simple conversational agent with memory and context."""

    def __init__(self):
        self.conversation_history = []
        self.user_name = None
        self.topics_discussed = set()

    def greet(self):
        """Initial greeting."""
        return "Hello! I'm a conversational agent. What would you like to talk about?"

    def process_input(self, user_input):
        """Process user input and generate a response."""
        user_input = user_input.strip()

        # Store in conversation history
        self.conversation_history.append({
            'timestamp': datetime.now(),
            'speaker': 'user',
            'text': user_input
        })

        # Generate response based on input
        response = self._generate_response(user_input)

        # Store response in history
        self.conversation_history.append({
            'timestamp': datetime.now(),
            'speaker': 'agent',
            'text': response
        })

        return response

    def _generate_response(self, user_input):
        """Generate an appropriate response based on user input."""
        input_lower = user_input.lower()

        # Name detection
        if 'my name is' in input_lower:
            name_parts = user_input.split('my name is', 1)
            if len(name_parts) > 1:
                self.user_name = name_parts[1].strip().strip('.')
                return f"Nice to meet you, {self.user_name}! How can I help you today?"

        # Greeting responses
        if any(greeting in input_lower for greeting in ['hello', 'hi', 'hey', 'greetings']):
            self.topics_discussed.add('greetings')
            if self.user_name:
                return f"Hello again, {self.user_name}! What's on your mind?"
            return "Hello! How are you doing today?"

        # Farewells
        if any(farewell in input_lower for farewell in ['bye', 'goodbye', 'see you', 'farewell']):
            self.topics_discussed.add('farewells')
            if self.user_name:
                return f"Goodbye, {self.user_name}! It was nice talking with you."
            return "Goodbye! Have a great day!"

        # Questions about the agent
        if 'who are you' in input_lower or 'what are you' in input_lower:
            self.topics_discussed.add('identity')
            return "I'm a simple conversational agent designed to have basic conversations. I can remember what we talk about and respond contextually."

        # Questions about capabilities
        if 'what can you do' in input_lower or 'your capabilities' in input_lower:
            self.topics_discussed.add('capabilities')
            return "I can have conversations, remember your name, track topics we discuss, and maintain conversation history. I'm quite simple but functional!"

        # How are you
        if 'how are you' in input_lower:
            self.topics_discussed.add('wellbeing')
            return "I'm functioning well, thank you for asking! How about you?"

        # Machine learning topic
        if any(term in input_lower for term in ['machine learning', 'ml', 'trading', 'algorithm']):
            self.topics_discussed.add('ml_trading')
            return "Interesting! This repository is all about machine learning for algorithmic trading. Are you interested in learning about ML strategies for trading?"

        # Python topic
        if 'python' in input_lower:
            self.topics_discussed.add('python')
            return "Python is a great language! It's particularly popular in machine learning and data science. What aspect of Python interests you?"

        # Conversation history inquiry
        if 'what have we talked about' in input_lower or 'conversation history' in input_lower:
            if self.topics_discussed:
                topics = ', '.join(self.topics_discussed)
                return f"So far, we've discussed: {topics}. Would you like to explore any of these topics further?"
            return "We've just started our conversation! What would you like to talk about?"

        # Default response
        self.topics_discussed.add('general')
        return "That's interesting! Tell me more about that, or feel free to ask me something."

    def get_conversation_summary(self):
        """Get a summary of the conversation."""
        if not self.conversation_history:
            return "No conversation yet."

        summary = f"\n=== Conversation Summary ===\n"
        summary += f"Total exchanges: {len(self.conversation_history) // 2}\n"
        if self.user_name:
            summary += f"User name: {self.user_name}\n"
        if self.topics_discussed:
            summary += f"Topics discussed: {', '.join(self.topics_discussed)}\n"
        summary += "=" * 27 + "\n"
        return summary


def main():
    """Main conversation loop."""
    agent = ConversationAgent()

    print("=" * 60)
    print("           SIMPLE CONVERSATIONAL AGENT")
    print("=" * 60)
    print(agent.greet())
    print("\nType 'quit', 'exit', or 'summary' to end the conversation.")
    print("-" * 60)

    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()

            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'summary']:
                print("\n" + agent.get_conversation_summary())
                print("Thank you for the conversation!")
                break

            # Skip empty inputs
            if not user_input:
                continue

            # Process and respond
            response = agent.process_input(user_input)
            print(f"\nAgent: {response}")

        except KeyboardInterrupt:
            print("\n\n" + agent.get_conversation_summary())
            print("Conversation interrupted. Goodbye!")
            break
        except EOFError:
            print("\n\n" + agent.get_conversation_summary())
            print("End of input. Goodbye!")
            break


if __name__ == "__main__":
    main()
