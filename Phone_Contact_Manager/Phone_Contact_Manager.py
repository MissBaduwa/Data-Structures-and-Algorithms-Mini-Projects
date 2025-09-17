"""
PHONE CONTACT MANAGER
---------------------
This project implements a phone contact management system using hash tables
with separate chaining (linked lists) to handle collisions.

Key Features:
1. Add new contacts with name and phone number
2. Search for contacts by name
3. Delete existing contacts
4. Display all contacts
5. Handle collisions using linked lists

Key Learning Goals:
- Understand hash table implementation
- Practice collision handling with separate chaining
- Work with linked lists
- Create a practical application with real-world use case
"""

# Import libraries
import hashlib


# ==================================================
# 1. LINKED LIST IMPLEMENTATION (FOR SEPARATE CHAINING)
# ==================================================
class ContactNode:
    """
    Represents a single node in the contact linked list.
    Each node stores a contact (name and phone number)
    and a reference to the next node in the chain.
    """

    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number
        self.next = None  # Reference to next node in the chain


class ContactLinkedList:
    """
    Linked list implementation for storing contacts.
    Used for handling hash table collisions via separate chaining.
    """

    def __init__(self):
        self.head = None  # First node in the linked list

    def add_contact(self, name, phone_number):
        """
        Add a new contact to the linked list.
        If a contact with the same name exists, it updates the phone number.

        Time Complexity: O(n) where n is the length of the linked list
        """
        new_node = ContactNode(name, phone_number)

        # If list is empty, add as head
        if self.head is None:
            self.head = new_node
            return True

        # Traverse the list to check if contact already exists
        current = self.head
        prev = None

        while current is not None:
            if current.name == name:
                # Update existing contact's phone number
                current.phone_number = phone_number
                return True
            prev = current
            current = current.next

        # Add new contact at the end of the list
        prev.next = new_node
        return True

    def search_contact(self, name):
        """
        Search for a contact by name in the linked list.

        Returns: Phone number if found, None otherwise

        Time Complexity: O(n) where n is the length of the linked list
        """
        current = self.head

        while current is not None:
            if current.name == name:
                return current.phone_number
            current = current.next

        return None

    def delete_contact(self, name):
        """
        Delete a contact from the linked list by name.

        Returns: True if contact was found and deleted, False otherwise

        Time Complexity: O(n) where n is the length of the linked list
        """
        # If list is empty
        if self.head is None:
            return False

        # If head node is to be deleted
        if self.head.name == name:
            self.head = self.head.next
            return True

        # Traverse the list to find the node to delete
        current = self.head
        prev = None

        while current is not None:
            if current.name == name:
                prev.next = current.next
                return True
            prev = current
            current = current.next

        return False

    def display_contacts(self):
        """
        Display all contacts in the linked list.

        Returns: List of (name, phone_number) tuples

        Time Complexity: O(n) where n is the length of the linked list
        """
        contacts = []
        current = self.head

        while current is not None:
            contacts.append((current.name, current.phone_number))
            current = current.next

        return contacts


# ==================================================
# 2. HASH TABLE IMPLEMENTATION
# ==================================================
class PhoneContactManager:
    """
    Phone contact manager using a hash table with separate chaining.

    The hash table uses a simple hashing function to map contact names
    to indices in the table. Collisions are handled using linked lists.

    Attributes:
        capacity: Size of the hash table
        table: Array of linked lists for storing contacts
        size: Current number of contacts in the manager
    """

    def __init__(self, capacity=10):
        """
        Initialize the phone contact manager with a given capacity.

        Parameters:
            capacity: Initial size of the hash table (default: 10)
        """
        self.capacity = capacity
        self.table = [ContactLinkedList() for _ in range(capacity)]
        self.size = 0  # Number of contacts stored

    def _hash_function(self, name):
        """
        Hash function that converts a name to an index in the hash table.

        Uses SHA-256 hashing for even distribution, then mod by capacity.

        Parameters:
            name: The contact name to hash

        Returns: Index in the hash table
        """
        # Convert name to bytes and hash using SHA-256
        name_bytes = name.encode('utf-8')
        hash_object = hashlib.sha256(name_bytes)
        hash_hex = hash_object.hexdigest()

        # Convert hexadecimal hash to integer and mod by capacity
        hash_int = int(hash_hex, 16)
        return hash_int % self.capacity

    def _load_factor(self):
        """
        Calculate the current load factor of the hash table.

        Load factor = number of elements / capacity
        Used to determine when to resize the table.

        Returns: Current load factor as float
        """
        return self.size / self.capacity

    def _resize_table(self):
        """
        Resize the hash table when the load factor becomes too high.
        Doubles the capacity and rehashes all existing contacts.

        Time Complexity: O(n) where n is the number of contacts
        """
        # Store current contacts
        all_contacts = self.get_all_contacts()

        # Double the capacity
        self.capacity *= 2
        self.table = [ContactLinkedList() for _ in range(self.capacity)]
        self.size = 0

        # Rehash all contacts
        for name, phone_number in all_contacts:
            self.add_contact(name, phone_number)

    def add_contact(self, name, phone_number):
        """
        Add a new contact to the phone book.

        Parameters:
            name: Contact name (string)
            phone_number: Contact phone number (string)

        Returns: True if contact was added successfully

        Time Complexity: O(1) average case, O(n) worst case with many collisions
        """
        # Check if we need to resize the table
        if self._load_factor() > 0.7:  # Resize when load factor > 70%
            self._resize_table()

        # Get hash index for the name
        index = self._hash_function(name)

        # Add contact to the linked list at that index
        success = self.table[index].add_contact(name, phone_number)

        if success:
            self.size += 1

        return success

    def search_contact(self, name):
        """
        Search for a contact by name.

        Parameters:
            name: Contact name to search for

        Returns: Phone number if found, None otherwise

        Time Complexity: O(1) average case, O(n) worst case with many collisions
        """
        index = self._hash_function(name)
        return self.table[index].search_contact(name)

    def delete_contact(self, name):
        """
        Delete a contact from the phone book.

        Parameters:
            name: Contact name to delete

        Returns: True if contact was found and deleted, False otherwise

        Time Complexity: O(1) average case, O(n) worst case with many collisions
        """
        index = self._hash_function(name)
        success = self.table[index].delete_contact(name)

        if success:
            self.size -= 1

        return success

    def get_all_contacts(self):
        """
        Get all contacts from the phone book.

        Returns: List of (name, phone_number) tuples

        Time Complexity: O(n) where n is the number of contacts
        """
        all_contacts = []

        for linked_list in self.table:
            contacts = linked_list.display_contacts()
            all_contacts.extend(contacts)

        return all_contacts

    def display_table_stats(self):
        """
        Display statistics about the hash table.

        Returns: Dictionary with table statistics
        """
        # Calculate chain lengths
        chain_lengths = []
        non_empty_chains = 0

        for linked_list in self.table:
            contacts = linked_list.display_contacts()
            chain_length = len(contacts)

            if chain_length > 0:
                chain_lengths.append(chain_length)
                non_empty_chains += 1

        # Calculate statistics
        if chain_lengths:
            avg_chain_length = sum(chain_lengths) / len(chain_lengths)
            max_chain_length = max(chain_lengths)
        else:
            avg_chain_length = 0
            max_chain_length = 0

        return {
            "capacity": self.capacity,
            "size": self.size,
            "load_factor": self._load_factor(),
            "non_empty_chains": non_empty_chains,
            "avg_chain_length": avg_chain_length,
            "max_chain_length": max_chain_length
        }


# ==================================================
# 3. USER INTERFACE
# ==================================================
def display_menu():
    """
    Display the main menu for the Phone Contact Manager.
    """
    print("\n" + "=" * 50)
    print("PHONE CONTACT MANAGER")
    print("=" * 50)
    print("1. Add a new contact")
    print("2. Search for a contact")
    print("3. Delete a contact")
    print("4. Display all contacts")
    print("5. Show table statistics")
    print("6. Exit")
    print("=" * 50)


def get_user_choice():
    """
    Get and validate user's menu choice.

    Returns: Validated user choice (integer between 1-6)
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Please enter a number between 1 and 6.")
        except ValueError:
            print("Please enter a valid number.")


def add_contact_ui(contact_manager):
    """
    User interface for adding a new contact.
    """
    print("\n--- ADD NEW CONTACT ---")
    name = input("Enter contact name: ").strip()

    if not name:
        print("Contact name cannot be empty.")
        return

    phone_number = input("Enter phone number: ").strip()

    if not phone_number:
        print("Phone number cannot be empty.")
        return

    if contact_manager.add_contact(name, phone_number):
        print(f"Contact '{name}' added successfully!")
    else:
        print(f"Failed to add contact '{name}'.")


def search_contact_ui(contact_manager):
    """
    User interface for searching a contact.
    """
    print("\n--- SEARCH CONTACT ---")
    name = input("Enter contact name to search: ").strip()

    if not name:
        print("Contact name cannot be empty.")
        return

    phone_number = contact_manager.search_contact(name)

    if phone_number:
        print(f"Contact found: {name} - {phone_number}")
    else:
        print(f"Contact '{name}' not found.")


def delete_contact_ui(contact_manager):
    """
    User interface for deleting a contact.
    """
    print("\n--- DELETE CONTACT ---")
    name = input("Enter contact name to delete: ").strip()

    if not name:
        print("Contact name cannot be empty.")
        return

    if contact_manager.delete_contact(name):
        print(f"Contact '{name}' deleted successfully!")
    else:
        print(f"Contact '{name}' not found.")


def display_all_contacts_ui(contact_manager):
    """
    User interface for displaying all contacts.
    """
    print("\n--- ALL CONTACTS ---")
    contacts = contact_manager.get_all_contacts()

    if not contacts:
        print("No contacts in the phone book.")
        return

    # Sort contacts alphabetically by name
    contacts.sort(key=lambda x: x[0].lower())

    for i, (name, phone_number) in enumerate(contacts, 1):
        print(f"{i}. {name}: {phone_number}")

    print(f"\nTotal contacts: {len(contacts)}")


def display_stats_ui(contact_manager):
    """
    User interface for displaying hash table statistics.
    """
    print("\n--- HASH TABLE STATISTICS ---")
    stats = contact_manager.display_table_stats()

    print(f"Table capacity: {stats['capacity']}")
    print(f"Number of contacts: {stats['size']}")
    print(f"Load factor: {stats['load_factor']:.2f}")
    print(f"Non-empty chains: {stats['non_empty_chains']}")
    print(f"Average chain length: {stats['avg_chain_length']:.2f}")
    print(f"Longest chain: {stats['max_chain_length']}")


# ==================================================
# 4. MAIN PROGRAM
# ==================================================
def main():
    """
    Main function to run the Phone Contact Manager application.
    """
    print("Initializing Phone Contact Manager...")
    contact_manager = PhoneContactManager()

    # Add some sample contacts
    sample_contacts = [
        ("Alice Johnson5"
         "", "555-0101"),
        ("Bob Smith", "555-0102"),
        ("Charlie Brown", "555-0103"),
        ("Diana Prince", "555-0104"),
        ("Evan Davis", "555-0105"),
        ("Fiona Clark", "555-0106"),
        ("George Wilson", "555-0107"),
        ("Hannah Moore", "555-0108"),
        ("Ian Thompson", "555-0109"),
        ("Jenny White", "555-0110"),
    ]

    for name, phone in sample_contacts:
        contact_manager.add_contact(name, phone)

    print("Sample contacts added. Ready to use!")

    # Main application loop
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            add_contact_ui(contact_manager)
        elif choice == 2:
            search_contact_ui(contact_manager)
        elif choice == 3:
            delete_contact_ui(contact_manager)
        elif choice == 4:
            display_all_contacts_ui(contact_manager)
        elif choice == 5:
            display_stats_ui(contact_manager)
        elif choice == 6:
            print("Thank you for using Phone Contact Manager. Goodbye!")
            break

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()