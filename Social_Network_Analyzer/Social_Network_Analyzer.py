"""
SOCIAL NETWORK CONNECTIONS ANALYZER
-----------------------------------
This project implements a social network analysis tool using graph data structures
to model relationships between people and analyze their connections.

Key Features:
1. Add users and friendships (edges between nodes)
2. Find mutual friends between two users
3. Suggest new friends based on mutual connections
4. Find the shortest connection path between two users
5. Identify influential users (those with most connections)
6. Detect communities using connected components

Key Learning Goals:
- Understand graph theory fundamentals
- Implement graph traversal algorithms (BFS, DFS)
- Apply graph algorithms to real-world social networks
- Practice with adjacency lists and matrix representations
"""

# Import libraries
import heapq
import random
from collections import deque, defaultdict


# ==================================================
# 1. GRAPH IMPLEMENTATION USING ADJACENCY LIST
# ==================================================
class SocialGraph:
    """
    Represents a social network as an undirected graph using adjacency lists.

    Attributes:
        graph: Dictionary where keys are user IDs and values are sets of friends
        users: Dictionary storing user information (name, age, etc.)
    """

    def __init__(self):
        """Initialize an empty social graph."""
        self.graph = defaultdict(set)  # Adjacency list representation
        self.users = {}  # Store user details
        self.next_user_id = 1  # Auto-incrementing user ID

    def add_user(self, name, age, interests=None):
        """
        Add a new user to the social network.

        Parameters:
            name: User's name
            age: User's age
            interests: List of user's interests (optional)

        Returns:
            user_id: The assigned ID for the new user
        """
        user_id = self.next_user_id
        self.users[user_id] = {
            'name': name,
            'age': age,
            'interests': interests or [],
            'id': user_id
        }
        self.graph[user_id] = set()  # Initialize with no friends
        self.next_user_id += 1
        return user_id

    def add_friendship(self, user1_id, user2_id):
        """
        Create a friendship between two users (undirected edge).

        Parameters:
            user1_id: ID of the first user
            user2_id: ID of the second user

        Returns:
            success: True if friendship was added, False otherwise
        """
        # Check if both users exist
        if user1_id not in self.users or user2_id not in self.users:
            return False

        # Add mutual friendship (undirected graph)
        self.graph[user1_id].add(user2_id)
        self.graph[user2_id].add(user1_id)
        return True

    def get_friends(self, user_id):
        """
        Get all friends of a user.

        Parameters:
            user_id: ID of the user

        Returns:
            friends: Set of friend IDs, or empty set if user doesn't exist
        """
        return self.graph.get(user_id, set())

    def get_mutual_friends(self, user1_id, user2_id):
        """
        Find mutual friends between two users.

        Parameters:
            user1_id: ID of the first user
            user2_id: ID of the second user

        Returns:
            mutual_friends: Set of user IDs who are friends with both users
        """
        friends1 = self.get_friends(user1_id)
        friends2 = self.get_friends(user2_id)
        return friends1 & friends2  # Set intersection

    def suggest_friends(self, user_id, max_suggestions=5):
        """
        Suggest new friends based on mutual connections (Friend of a Friend).
        Uses a simple scoring system: more mutual friends = better suggestion.

        Parameters:
            user_id: ID of the user to get suggestions for
            max_suggestions: Maximum number of suggestions to return

        Returns:
            suggestions: List of (user_id, score) tuples, sorted by score
        """
        if user_id not in self.users:
            return []

        # Get current friends
        current_friends = self.get_friends(user_id)

        # Score potential friends (not already friends)
        suggestions = {}
        for friend_id in current_friends:
            for friend_of_friend_id in self.get_friends(friend_id):
                # Skip if already friends or is the user themselves
                if (friend_of_friend_id == user_id or
                        friend_of_friend_id in current_friends):
                    continue

                # Calculate score based on number of mutual friends
                if friend_of_friend_id not in suggestions:
                    mutual_friends = self.get_mutual_friends(user_id, friend_of_friend_id)
                    suggestions[friend_of_friend_id] = len(mutual_friends)

        # Sort by score (highest first) and return top suggestions
        sorted_suggestions = sorted(suggestions.items(), key=lambda x: x[1], reverse=True)
        return sorted_suggestions[:max_suggestions]

    def find_shortest_path(self, start_id, end_id):
        """
        Find the shortest path between two users using BFS.

        Parameters:
            start_id: Starting user ID
            end_id: Target user ID

        Returns:
            path: List of user IDs representing the shortest path, or empty list if no path exists
        """
        if start_id not in self.users or end_id not in self.users:
            return []

        # BFS initialization
        queue = deque([(start_id, [start_id])])  # (current_node, path)
        visited = set([start_id])

        while queue:
            current_id, path = queue.popleft()

            # Check if we reached the target
            if current_id == end_id:
                return path

            # Explore friends
            for friend_id in self.get_friends(current_id):
                if friend_id not in visited:
                    visited.add(friend_id)
                    queue.append((friend_id, path + [friend_id]))

        return []  # No path found

    def find_most_influential_users(self, top_n=5):
        """
        Find users with the most connections (degree centrality).

        Parameters:
            top_n: Number of top influential users to return

        Returns:
            influential_users: List of (user_id, degree) tuples, sorted by degree
        """
        # Calculate degree for each user
        degrees = [(user_id, len(friends)) for user_id, friends in self.graph.items()]

        # Sort by degree (highest first)
        degrees.sort(key=lambda x: x[1], reverse=True)
        return degrees[:top_n]

    def find_communities(self):
        """
        Detect connected components in the social graph (communities).
        Uses BFS to find all connected components.

        Returns:
            communities: List of sets, where each set contains user IDs in a community
        """
        visited = set()
        communities = []

        for user_id in self.users:
            if user_id not in visited:
                # Found a new community
                community = set()
                queue = deque([user_id])
                visited.add(user_id)

                while queue:
                    current_id = queue.popleft()
                    community.add(current_id)

                    for friend_id in self.get_friends(current_id):
                        if friend_id not in visited:
                            visited.add(friend_id)
                            queue.append(friend_id)

                communities.append(community)

        return communities

    def calculate_network_statistics(self):
        """
        Calculate various statistics about the social network.

        Returns:
            stats: Dictionary containing network statistics
        """
        total_users = len(self.users)
        total_friendships = sum(len(friends) for friends in self.graph.values()) // 2  # Undirected

        # Calculate average degree
        avg_degree = total_friendships * 2 / total_users if total_users > 0 else 0

        # Find connected components (communities)
        communities = self.find_communities()
        community_sizes = [len(community) for community in communities]

        return {
            'total_users': total_users,
            'total_friendships': total_friendships,
            'average_connections': avg_degree,
            'number_of_communities': len(communities),
            'largest_community': max(community_sizes) if community_sizes else 0,
            'smallest_community': min(community_sizes) if community_sizes else 0
        }


# ==================================================
# 2. SAMPLE DATA GENERATION
# ==================================================
def generate_sample_data(graph, num_users=20, avg_friends=5):
    """
    Generate sample social network data for demonstration.

    Parameters:
        graph: SocialGraph instance to populate
        num_users: Number of users to generate
        avg_friends: Average number of friends per user
    """
    # Sample names and interests for variety
    names = ["Emma", "Noah", "Olivia", "Liam", "Ava", "William", "Sophia", "Mason",
             "Isabella", "James", "Mia", "Benjamin", "Charlotte", "Jacob", "Amelia",
             "Michael", "Harper", "Elijah", "Evelyn", "Ethan"]

    interests = ["reading", "gaming", "sports", "music", "travel", "cooking",
                 "photography", "art", "dancing", "hiking", "movies", "technology"]

    # Add users
    user_ids = []
    for i in range(num_users):
        name = random.choice(names) + " " + random.choice(names)
        age = random.randint(18, 65)
        user_interests = random.sample(interests, k=random.randint(1, 4))
        user_id = graph.add_user(name, age, user_interests)
        user_ids.append(user_id)

    # Add friendships (create a reasonably connected graph)
    for user_id in user_ids:
        # Each user gets between 1 and 2*avg_friends friends
        num_friends = random.randint(1, avg_friends * 2)

        # Get potential friends (not already friends and not self)
        potential_friends = [uid for uid in user_ids if uid != user_id and uid not in graph.get_friends(user_id)]

        # Randomly select friends
        if potential_friends:
            friends_to_add = random.sample(potential_friends, k=min(num_friends, len(potential_friends)))
            for friend_id in friends_to_add:
                graph.add_friendship(user_id, friend_id)


# ==================================================
# 3. USER INTERFACE
# ==================================================
def display_menu():
    """Display the main menu for the Social Network Analyzer."""
    print("\n" + "=" * 60)
    print("SOCIAL NETWORK CONNECTIONS ANALYZER")
    print("=" * 60)
    print("1. View all users")
    print("2. Add a new user")
    print("3. Add friendship between users")
    print("4. View a user's friends")
    print("5. Find mutual friends between two users")
    print("6. Get friend suggestions for a user")
    print("7. Find shortest connection path between users")
    print("8. Find most influential users")
    print("9. Detect communities in the network")
    print("10. View network statistics")
    print("11. Generate sample network")
    print("12. Exit")
    print("=" * 60)


def get_user_choice():
    """
    Get and validate user's menu choice.

    Returns:
        choice: Validated user choice (integer between 1-12)
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-12): "))
            if 1 <= choice <= 12:
                return choice
            else:
                print("Please enter a number between 1 and 12.")
        except ValueError:
            print("Please enter a valid number.")


def display_users(graph):
    """Display all users in the social network."""
    print("\n--- ALL USERS ---")
    if not graph.users:
        print("No users in the network.")
        return

    for user_id, user_info in graph.users.items():
        friends_count = len(graph.get_friends(user_id))
        print(f"ID: {user_id}, Name: {user_info['name']}, Age: {user_info['age']}, "
              f"Interests: {', '.join(user_info['interests'])}, Friends: {friends_count}")


def add_user_ui(graph):
    """User interface for adding a new user."""
    print("\n--- ADD NEW USER ---")
    name = input("Enter user name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Enter user age: "))
        if age < 1 or age > 120:
            print("Please enter a valid age (1-120).")
            return
    except ValueError:
        print("Please enter a valid number for age.")
        return

    interests = input("Enter user interests (comma-separated, or press Enter for none): ").strip()
    interests_list = [interest.strip() for interest in interests.split(",")] if interests else []

    user_id = graph.add_user(name, age, interests_list)
    print(f"User '{name}' added with ID: {user_id}")


def add_friendship_ui(graph):
    """User interface for adding a friendship."""
    print("\n--- ADD FRIENDSHIP ---")

    try:
        user1_id = int(input("Enter first user ID: "))
        user2_id = int(input("Enter second user ID: "))
    except ValueError:
        print("Please enter valid user IDs.")
        return

    if user1_id not in graph.users or user2_id not in graph.users:
        print("One or both user IDs not found.")
        return

    if graph.add_friendship(user1_id, user2_id):
        user1_name = graph.users[user1_id]['name']
        user2_name = graph.users[user2_id]['name']
        print(f"Friendship added between {user1_name} and {user2_name}!")
    else:
        print("Failed to add friendship.")


def view_friends_ui(graph):
    """User interface for viewing a user's friends."""
    print("\n--- VIEW FRIENDS ---")

    try:
        user_id = int(input("Enter user ID: "))
    except ValueError:
        print("Please enter a valid user ID.")
        return

    if user_id not in graph.users:
        print("User ID not found.")
        return

    friends = graph.get_friends(user_id)
    user_name = graph.users[user_id]['name']

    if not friends:
        print(f"{user_name} has no friends yet.")
        return

    print(f"\n{user_name}'s friends:")
    for friend_id in friends:
        friend_info = graph.users[friend_id]
        print(f"ID: {friend_id}, Name: {friend_info['name']}, Age: {friend_info['age']}")


def find_mutual_friends_ui(graph):
    """User interface for finding mutual friends."""
    print("\n--- FIND MUTUAL FRIENDS ---")

    try:
        user1_id = int(input("Enter first user ID: "))
        user2_id = int(input("Enter second user ID: "))
    except ValueError:
        print("Please enter valid user IDs.")
        return

    if user1_id not in graph.users or user2_id not in graph.users:
        print("One or both user IDs not found.")
        return

    mutual_friends = graph.get_mutual_friends(user1_id, user2_id)
    user1_name = graph.users[user1_id]['name']
    user2_name = graph.users[user2_id]['name']

    if not mutual_friends:
        print(f"{user1_name} and {user2_name} have no mutual friends.")
        return

    print(f"\nMutual friends between {user1_name} and {user2_name}:")
    for friend_id in mutual_friends:
        friend_info = graph.users[friend_id]
        print(f"ID: {friend_id}, Name: {friend_info['name']}")


def suggest_friends_ui(graph):
    """User interface for getting friend suggestions."""
    print("\n--- FRIEND SUGGESTIONS ---")

    try:
        user_id = int(input("Enter user ID: "))
    except ValueError:
        print("Please enter a valid user ID.")
        return

    if user_id not in graph.users:
        print("User ID not found.")
        return

    suggestions = graph.suggest_friends(user_id)
    user_name = graph.users[user_id]['name']

    if not suggestions:
        print(f"No friend suggestions for {user_name} at this time.")
        return

    print(f"\nFriend suggestions for {user_name}:")
    for friend_id, score in suggestions:
        friend_info = graph.users[friend_id]
        mutual_friends = graph.get_mutual_friends(user_id, friend_id)
        print(f"ID: {friend_id}, Name: {friend_info['name']}, "
              f"Score: {score}, Mutual friends: {len(mutual_friends)}")


def find_shortest_path_ui(graph):
    """User interface for finding the shortest path between users."""
    print("\n--- SHORTEST CONNECTION PATH ---")

    try:
        start_id = int(input("Enter starting user ID: "))
        end_id = int(input("Enter target user ID: "))
    except ValueError:
        print("Please enter valid user IDs.")
        return

    if start_id not in graph.users or end_id not in graph.users:
        print("One or both user IDs not found.")
        return

    path = graph.find_shortest_path(start_id, end_id)
    start_name = graph.users[start_id]['name']
    end_name = graph.users[end_id]['name']

    if not path:
        print(f"No connection path found between {start_name} and {end_name}.")
        return

    print(f"\nShortest connection path between {start_name} and {end_name}:")
    for i, user_id in enumerate(path):
        user_info = graph.users[user_id]
        print(f"{i + 1}. {user_info['name']} (ID: {user_id})")


def find_influential_users_ui(graph):
    """User interface for finding most influential users."""
    print("\n--- MOST INFLUENTIAL USERS ---")

    try:
        top_n = int(input("How many top influencers to show? (default: 5): ") or "5")
    except ValueError:
        print("Please enter a valid number.")
        return

    influencers = graph.find_most_influential_users(top_n)

    if not influencers:
        print("No users in the network.")
        return

    print(f"\nTop {top_n} most influential users:")
    for i, (user_id, degree) in enumerate(influencers, 1):
        user_info = graph.users[user_id]
        print(f"{i}. {user_info['name']} (ID: {user_id}) - {degree} connections")


def detect_communities_ui(graph):
    """User interface for detecting communities."""
    print("\n--- COMMUNITY DETECTION ---")

    communities = graph.find_communities()

    if not communities:
        print("No communities found.")
        return

    print(f"Found {len(communities)} communities in the network:")
    for i, community in enumerate(communities, 1):
        print(f"\nCommunity {i} ({len(community)} members):")
        for user_id in community:
            user_info = graph.users[user_id]
            print(f"  - {user_info['name']} (ID: {user_id})")


def view_statistics_ui(graph):
    """User interface for viewing network statistics."""
    print("\n--- NETWORK STATISTICS ---")

    stats = graph.calculate_network_statistics()

    print(f"Total users: {stats['total_users']}")
    print(f"Total friendships: {stats['total_friendships']}")
    print(f"Average connections per user: {stats['average_connections']:.2f}")
    print(f"Number of communities: {stats['number_of_communities']}")
    print(f"Largest community: {stats['largest_community']} users")
    print(f"Smallest community: {stats['smallest_community']} users")


def generate_sample_ui(graph):
    """User interface for generating sample data."""
    print("\n--- GENERATE SAMPLE NETWORK ---")

    try:
        num_users = int(input("How many users? (default: 20): ") or "20")
        avg_friends = int(input("Average friends per user? (default: 5): ") or "5")
    except ValueError:
        print("Please enter valid numbers.")
        return

    generate_sample_data(graph, num_users, avg_friends)
    print(f"Sample network generated with {num_users} users!")


# ==================================================
# 4. MAIN PROGRAM
# ==================================================
def main():
    """Main function to run the Social Network Analyzer application."""
    print("Initializing Social Network Analyzer...")
    social_graph = SocialGraph()

    # Generate some sample data to start with
    generate_sample_data(social_graph, num_users=10, avg_friends=3)
    print("Sample network generated. Ready to use!")

    # Main application loop
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            display_users(social_graph)
        elif choice == 2:
            add_user_ui(social_graph)
        elif choice == 3:
            add_friendship_ui(social_graph)
        elif choice == 4:
            view_friends_ui(social_graph)
        elif choice == 5:
            find_mutual_friends_ui(social_graph)
        elif choice == 6:
            suggest_friends_ui(social_graph)
        elif choice == 7:
            find_shortest_path_ui(social_graph)
        elif choice == 8:
            find_influential_users_ui(social_graph)
        elif choice == 9:
            detect_communities_ui(social_graph)
        elif choice == 10:
            view_statistics_ui(social_graph)
        elif choice == 11:
            generate_sample_ui(social_graph)
        elif choice == 12:
            print("Thank you for using Social Network Analyzer. Goodbye!")
            break

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()