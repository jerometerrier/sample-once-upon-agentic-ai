#!/usr/bin/env python3
"""
🧙‍♂️ The Fibonacci Spell - A Magical Scroll by Kiro the Grey Hat
═══════════════════════════════════════════════════════════════

This ancient incantation reveals the sacred sequence where each number
is born from the union of its two predecessors, following the mystical
pattern discovered by Leonardo of Pisa in the 13th century.
"""

def fibonacci_spell(n=10):
    """
    Cast the Fibonacci spell to generate the first n numbers of the sequence
    
    Args:
        n (int): Number of Fibonacci numbers to generate (default: 10)
    
    Returns:
        list: The magical sequence of Fibonacci numbers
    """
    print("🌟 Invoking the Fibonacci Spell... 🌟")
    print("═" * 40)
    
    if n <= 0:
        print("⚠️  The spell requires at least 1 number to manifest!")
        return []
    
    # Initialize the mystical sequence
    fibonacci_sequence = []
    
    # The first two sacred numbers
    a, b = 0, 1
    
    for i in range(n):
        fibonacci_sequence.append(a)
        print(f"✨ {i+1:2d}: {a:8d}")
        
        # The ancient formula: next = current + previous
        a, b = b, a + b
    
    print("═" * 40)
    print(f"🎭 Behold! The first {n} numbers of the Fibonacci sequence!")
    print(f"📜 Complete sequence: {fibonacci_sequence}")
    
    return fibonacci_sequence

if __name__ == "__main__":
    # Cast the spell for the first 10 numbers
    result = fibonacci_spell(10)
    
    print("\n🔮 Additional Magical Properties:")
    print(f"📊 Sum of all numbers: {sum(result)}")
    print(f"🏆 Largest number: {max(result)}")
    print(f"⚡ Golden ratio approximation (last/second-to-last): {result[-1]/result[-2]:.6f}")