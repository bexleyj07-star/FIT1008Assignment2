from __future__ import annotations
from constants import PlayerPosition, PlayerStats
from data_structures import hash_table


class Player:

    def __init__(self, name: str, position: PlayerPosition, age: int) -> None:
        """
        Constructor for the Player class

        Args:
            name (str): The name of the player
            position (PlayerPosition): The position of the player
            age (int): The age of the player

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n + m); 
            Worst Case Complexity: O(n + m); 
                    where n is the length of the ArrayR used to initialise the Hash table.
                    where m is the length of PlayerStats (assuming non constant).

        """
        self.name = name
        self.position = position
        self.age = age
        self.statistics = hash_table.LinearProbeTable[PlayerStats,int]()

        for stat in PlayerStats:
            self.statistics.__setitem__(stat.name,0)

    def reset_stats(self) -> None:
        """
        Reset the stats of the player

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n) where n is the length of PlayerStats. (treating it as a variable not constant)
            Worst Case Complexity: O(n) where n is the length of PlayerStats. (treating it as a variable not constant)

        """
        for stat in PlayerStats:
            self.statistics.__setitem__(stat.name,0)

    def get_name(self) -> str:
        """
        Get the name of the player

        Returns:
            str: The name of the player

        Complexity:
            Best Case Complexity: O(1), just returning a value.
            Worst Case Complexity: O(1), just returning a value.
        """
        return self.name

    def get_position(self) -> PlayerPosition:
        """
        Get the position of the player

        Returns:
            PlayerPosition: The position of the player

        Complexity:
            Best Case Complexity: O(1), just returning a value.
            Worst Case Complexity: O(1), just returning a value.
        """
        return self.position

    def get_statistics(self):
        """
        Get the statistics of the player

        Returns:
            statistics: The players' statistics

        Complexity:
            Best Case Complexity: O(M * K), where k is the length of stat.name, where M refers to the the length of PlayerStats or of the self.statistics attribute (proportional to each other).
            Worst Case Complexity: O(M * K), where k is the length of stat.name, where M refers to the the length of PlayerStats or of the self.statistics attribute (proportional to each other).
        """
        for stat in PlayerStats:
            print(f"{stat.value}: {self.statistics.__getitem__(stat.name)}")

    def __setitem__(self, statistic: PlayerStats, value: int) -> None:
        """
        Set the value of the player's stat based on the key that is passed.

        Args:
            statistic (PlayerStat): The key of the stat
            value (int): The value of the stat

        Returns:
            None

        Complexity:
            Best Case Complexity: O(K), where k is the length of statistic.name, when the item was able to be set in the first slot of the hash table.
            Worst Case Complexity: O(K + N), where k is the length of statistic.name, when we've searched the entire table for the slot to insert the data where N is the tablesize.
        """
        self.statistics.__setitem__(statistic.name,value)
        
    def __getitem__(self, statistic: PlayerStats) -> int:
        """
        Get the value of the player's stat based on the key that is passed.

        Args:
            statistic (PlayerStat): The key of the stat

        Returns:
            int: The value of the stat

        Complexity:
            Best Case Complexity: O(K), where k is the length of statistic.name, when the item being saught after is in the first slot of the hash table.
            Worst Case Complexity: O(K + N), where k is the length of statistic.name, when we've searched the entire table to find the item where N is the tablesize.
        """
        return self.statistics.__getitem__(statistic.name)

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the player object.

        Complexity:
            Analysis not required.
        """
        return (f"player name: {self.name}, player age: {self.age}, player position: {self.position}")

    def __repr__(self) -> str:
        """Returns a string representation of the Player object.
        Useful for debugging or when the Player is held in another data structure."""
        return self.__str__()
