"""
Sherlock Cipher Game - Game Engine
Game Master untuk gamifikasi kriptografi bertema Sherlock Holmes
"""

import os
import sys
from playfair_cipher import (
    create_playfair_matrix, 
    playfair_encrypt, 
    playfair_decrypt,
    display_matrix
)
from cases import get_case_by_id, get_all_cases, get_cases_by_difficulty


class SherlockCipherGame:
    def __init__(self):
        self.current_case = None
        self.player_name = ""
        self.score = 0
        self.attempts = 0
        self.max_attempts = 3
        
    def clear_screen(self):
        """Membersihkan layar console"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Menampilkan header game"""
        print("╔═══════════════════════════════════════════════════════════╗")
        print("║                                                           ║")
        print("║        🕵️  SHERLOCK CIPHER CHALLENGE  🔍                 ║")
        print("║                                                           ║")
        print("║           Playfair Cipher Cryptography Game              ║")
        print("║                                                           ║")
        print("╚═══════════════════════════════════════════════════════════╝")
        print()
    
    def print_separator(self):
        """Menampilkan garis pemisah"""
        print("\n" + "─" * 63 + "\n")
    
    def welcome_screen(self):
        """Layar sambutan"""
        self.clear_screen()
        self.print_header()
        print("Welcome to 221B Baker Street, Detective!")
        print()
        self.player_name = input("🎩 Enter your detective name: ").strip()
        if not self.player_name:
            self.player_name = "Detective"
        print(f"\nGreetings, {self.player_name}! Ready to solve some mysteries?")
        input("\nPress Enter to continue...")
    
    def show_case_list(self):
        """Menampilkan daftar kasus"""
        self.clear_screen()
        self.print_header()
        print(f"🗂️  CASE FILES - Detective {self.player_name}\n")
        
        cases = get_all_cases()
        
        print("┌─────┬────────────────────────────────┬──────────┬────────────┐")
        print("│ ID  │ Title                          │ Mode     │ Difficulty │")
        print("├─────┼────────────────────────────────┼──────────┼────────────┤")
        
        for case in cases:
            mode_icon = "🕵️" if case["mode"] == "decrypt" else "🎩"
            mode_text = "Sherlock" if case["mode"] == "decrypt" else "Moriarty"
            title = case["title"][:28].ljust(28)
            diff = case["difficulty"][:10].ljust(10)
            print(f"│ {case['id']:2d}  │ {title} │ {mode_icon} {mode_text} │ {diff} │")
        
        print("└─────┴────────────────────────────────┴──────────┴────────────┘")
        print()
    
    def display_case_intro(self, case):
        """Menampilkan intro kasus"""
        self.clear_screen()
        self.print_header()
        
        # Mode icon
        if case["mode"] == "decrypt":
            print("🕵️‍♂️🔍 SHERLOCK MODE - DECRYPT THE MESSAGE")
        else:
            print("🎩💀 MORIARTY MODE - ENCRYPT THE MESSAGE")
        
        self.print_separator()
        
        print(f"🎬 CASE #{case['id']}: {case['title']}")
        print(f"📊 Difficulty: {case['difficulty']}")
        self.print_separator()
        
        print("📖 STORY:\n")
        print(case["story"])
        self.print_separator()
        
        if case["mode"] == "decrypt":
            print(f"📜 CIPHERTEXT:\n{case['ciphertext']}")
        else:
            print(f"📜 PLAINTEXT TO ENCRYPT:\n{case['plaintext']}")
        
        self.print_separator()
        print("🔑 Your task: Find the KEY hidden in the story!")
        print()
    
    def get_player_key(self):
        """Meminta input key dari pemain"""
        print("💡 COMMANDS:")
        print("   • Enter the key you discovered")
        print("   • Type 'hint' for a clue")
        print("   • Type 'solution' to give up and see the answer")
        print("   • Type 'back' to return to case selection")
        print()
        
        key_input = input("🔐 Enter your key guess: ").strip().upper()
        return key_input
    
    def verify_key(self, player_key, correct_key):
        """Memverifikasi apakah key benar"""
        return player_key.upper() == correct_key.upper()
    
    def show_hint(self, case):
        """Menampilkan hint"""
        print("\n💡 HINT:")
        print(f"   {case['hint']}")
        print()
    
    def show_solution(self, case):
        """Menampilkan solusi lengkap"""
        self.clear_screen()
        self.print_header()
        print("📋 SOLUTION REVEALED\n")
        print(f"🔑 Correct Key: {case['key']}")
        print()
        
        matrix = create_playfair_matrix(case['key'])
        display_matrix(matrix)
        
        if case["mode"] == "decrypt":
            print(f"📜 Ciphertext: {case['ciphertext']}")
            print(f"✅ Plaintext:  {case['plaintext']}")
        else:
            print(f"📜 Plaintext:  {case['plaintext']}")
            print(f"✅ Ciphertext: {case['ciphertext']}")
        
        print()
    
    def play_case(self, case):
        """Main gameplay untuk satu kasus"""
        self.current_case = case
        self.attempts = 0
        
        self.display_case_intro(case)
        
        while self.attempts < self.max_attempts:
            player_input = self.get_player_key()
            
            # Command handling
            if player_input == "HINT":
                self.show_hint(case)
                continue
            
            elif player_input == "SOLUTION":
                self.show_solution(case)
                input("\nPress Enter to return to case selection...")
                return False
            
            elif player_input == "BACK":
                return False
            
            # Key verification
            if self.verify_key(player_input, case["key"]):
                print("\n✅ Brilliant, detective! The matrix unlocks!\n")
                matrix = create_playfair_matrix(case["key"])
                display_matrix(matrix)
                
                # Proceed to encrypt/decrypt
                self.cipher_phase(case, case["key"])
                return True
            
            else:
                self.attempts += 1
                remaining = self.max_attempts - self.attempts
                print(f"\n❌ Matrix gagal terbuka! Wrong key.")
                if remaining > 0:
                    print(f"   You have {remaining} attempt(s) remaining.\n")
                else:
                    print(f"   No attempts left! Showing solution...\n")
                    self.show_solution(case)
                    input("\nPress Enter to return to case selection...")
                    return False
        
        return False
    
    def cipher_phase(self, case, key):
        """Phase enkripsi/dekripsi setelah key benar"""
        if case["mode"] == "decrypt":
            print("🔓 Now decrypt the ciphertext using the matrix!\n")
            player_plaintext = input("Enter your decrypted plaintext: ").strip().upper()
            player_plaintext = ''.join(filter(str.isalpha, player_plaintext))
            
            correct_plaintext = case["plaintext"].upper().replace('J', 'I')
            player_plaintext = player_plaintext.replace('J', 'I')
            
            if player_plaintext == correct_plaintext or player_plaintext.replace('X', '') == correct_plaintext.replace('X', ''):
                print("\n🎉 CASE SOLVED! Magnificent work, detective!")
                self.score += 100
            else:
                actual = playfair_decrypt(case["ciphertext"], key)
                print(f"\n❌ Not quite right. The correct plaintext was: {actual}")
                self.score += 30
        
        else:  # encrypt mode
            print("🔐 Now encrypt the plaintext using the matrix!\n")
            player_ciphertext = input("Enter your encrypted ciphertext: ").strip().upper()
            player_ciphertext = ''.join(filter(str.isalpha, player_ciphertext))
            
            correct_ciphertext = case["ciphertext"].upper()
            
            if player_ciphertext == correct_ciphertext:
                print("\n🎉 PERFECT ENCRYPTION! Moriarty would be impressed!")
                self.score += 100
            else:
                actual = playfair_encrypt(case["plaintext"], key)
                print(f"\n❌ Not quite right. The correct ciphertext was: {actual}")
                self.score += 30
        
        print(f"\n⭐ Current Score: {self.score}")
        input("\nPress Enter to continue...")
    
    def main_menu(self):
        """Menu utama game"""
        while True:
            self.clear_screen()
            self.print_header()
            print(f"👤 Detective: {self.player_name}")
            print(f"⭐ Score: {self.score}\n")
            
            print("📋 MAIN MENU:\n")
            print("   1. View Case Files")
            print("   2. Play a Case")
            print("   3. Filter by Difficulty")
            print("   4. View Score")
            print("   5. Exit Game")
            print()
            
            choice = input("Select an option (1-5): ").strip()
            
            if choice == "1":
                self.show_case_list()
                input("\nPress Enter to return to menu...")
            
            elif choice == "2":
                self.show_case_list()
                case_id = input("\nEnter Case ID to play (or 'back'): ").strip()
                if case_id.isdigit():
                    case = get_case_by_id(int(case_id))
                    if case:
                        self.play_case(case)
                    else:
                        print("Case not found!")
                        input("Press Enter to continue...")
            
            elif choice == "3":
                print("\nDifficulty levels: Easy, Medium, Hard")
                diff = input("Enter difficulty: ").strip()
                cases = get_cases_by_difficulty(diff)
                if cases:
                    print(f"\nCases with {diff} difficulty:")
                    for case in cases:
                        print(f"  • Case #{case['id']}: {case['title']}")
                else:
                    print("No cases found for that difficulty.")
                input("\nPress Enter to continue...")
            
            elif choice == "4":
                print(f"\n⭐ Your current score: {self.score}")
                input("\nPress Enter to continue...")
            
            elif choice == "5":
                self.clear_screen()
                self.print_header()
                print(f"Thank you for playing, {self.player_name}!")
                print(f"Final Score: {self.score}")
                print("\n🕵️ Until next time, detective! 🔍\n")
                sys.exit(0)
            
            else:
                print("Invalid choice!")
                input("Press Enter to continue...")
    
    def run(self):
        """Menjalankan game"""
        self.welcome_screen()
        self.main_menu()


def main():
    """Entry point game"""
    game = SherlockCipherGame()
    game.run()


if __name__ == "__main__":
    main()
