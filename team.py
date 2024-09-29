from __future__ import annotations
from data_structures.referential_array import ArrayR
from constants import GameResult, PlayerPosition, PlayerStats, TeamStats, PlayerPositionInt
from player import Player
from typing import Collection, Union, TypeVar
from data_structures import hash_table
from data_structures import linked_queue
from data_structures import linked_list

T = TypeVar("T")


class Team:
    team_count = 0  
    
    def __init__(self, team_name: str, players: ArrayR[Player]) -> None:
        """
        Constructor for the Team class

        Args:
            team_name (str): The name of the team
            players (ArrayR[Player]): The players of the team

        Returns:
            None

        Complexity:
            Best Case Complexity: O(n + m + k);
            Worst Case Complexity: O(n + m + k);
                    where n is the length of the array size used to intialise the hash table,
                    where m is the length of the player array being passed to the function,
                    where k is the length of PlayerPositions (assuming non constant).
        """
        #Notes to examiner - the noted out parts are my attempt at using a has table with seperate chaining,
        #                    however I could not get it to work no matter what I did, so I opted to go with a,
        #                    simpler implementation that would actually run as opposed to a more complex one that didnt work
        Team.team_count += 1
        self.Player_count = 0
        self.number = Team.team_count
        self.name = team_name
       
        self.statistics = hash_table.LinearProbeTable[TeamStats,int](hash_table.LinearProbeTable.TABLE_SIZES)
        for stat in TeamStats:
            self.statistics.__setitem__(stat.name,0)
        last5res = linked_queue.LinkedQueue()
        self.statistics.__setitem__(TeamStats.LAST_FIVE_RESULTS.name,last5res)
       
        #self.players = hash_table_separate_chaining.HashTableSeparateChaining()
        #for i in range(0,players.__len__()):
        #    currentplayer = players.__getitem__(i)
        #    self.add_player(currentplayer)
        self.players = linked_list.LinkedList()
        for _ in range(PlayerPosition.__len__()):
            self.players.append(linked_list.LinkedList())
        for i in range(players.__len__()):
            self.add_player(players.__getitem__(i))

    def reset_stats(self) -> None:
        """
        Resets all the statistics of the team to the values they were during init.

        Complexity:
            Best Case Complexity: O(M * K), where k is the length of stat.name, where M refers to the the length of TeamStats or of the self.statistics attribute (proportional to each other).
            Worst Case Complexity: O(M * K), where k is the length of stat.name, where M refers to the the length of TeamStats or of the self.statistics attribute (proportional to each other).
        """
        for stat in TeamStats:
            if stat == TeamStats.LAST_FIVE_RESULTS:
                continue
            else:
                self.statistics.__setitem__(stat.name,0)
        newlast5res = linked_queue.LinkedQueue()
        self.statistics.__setitem__(TeamStats.LAST_FIVE_RESULTS.name,newlast5res)

    def add_player(self, player: Player) -> None:
        """
        Adds a player to the team.

        Args:
            player (Player): The player to add

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) when the player being added is a GOALKEEPER (see getPositionList).
            Worst Case Complexity: O(n) where n is the length of self.players (see getPositionList).
        """
        #position = player.get_position()
        #self.players.__setitem__(position.name,player)
        position = player.get_position()
        linklist = self.getPositionList(position)
        linklist.append(player)
        self.Player_count += 1

    def remove_player(self, player: Player) -> None:
        """
        Removes a player from the team.

        Args:
            player (Player): The player to remove

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) where the player being removed is a GOALKEEPER (see getPositionList) and is at the start of the GOALKEEPER linklist.
            Worst Case Complexity: O(N + M) where N is the length of Self.players, and M is the length of the respective players positions' linklist. Assuming the player is a STRIKER and was added last to the linklist.
        """
        #Position = player.get_position()
        #if Position not in self.players:
        #    raise KeyError(f"Position {Position} not in team")
       
        #player_list = self.players[Position.name]


        #for index, currentplayer in enumerate(player_list):
        #    if currentplayer == player:
        #        player_list.delete_at_index(index)
        #        return


        #raise KeyError(f"Player {player} not in team")
        position = player.get_position()
        linklist = self.getPositionList(position)
       
        index = linklist.index(player)
        linklist.delete_at_index(index)
        self.Player_count -= 1

    def get_number(self) -> int:
        """
        Returns the number of the team.

        Complexity:
            Analysis not required.
        """
        return self.number

    def get_name(self) -> str:
        """
        Returns the name of the team.

        Complexity:
            Analysis not required.
        """
        return self.name

    def get_players(self, position: Union[PlayerPosition, None] = None) -> Union[Collection[Player], None]:
        """
        Returns the players of the team that play in the specified position.
        If position is None, it should return ALL players in the team.
        You may assume the position will always be valid.
        Args:
            position (Union[PlayerPosition, None]): The position of the players to return

        Returns:
            Collection[Player]: The players that play in the specified position
            held in a valid data structure provided to you within
            the data_structures folder this includes the ArrayR
            which was previously prohibited.

            None: When no players match the criteria / team has no players

        Complexity:
            Best Case Complexity: O(1) when there are no players in the team.
            Worst Case Complexity: O(N * M), where N is the length of the self.players linklist, and M is the length of the largest linklist embedded within the self.players linklist, when you have to return every every player in the team in every position.
        """
        #returnablelist = linked_list.LinkedList()
        #givenposition = position
        #
        #if givenposition is None:
        #    for i in self.players.table:
        #        if i is not None:
        #            for _, player in i:
        #                returnablelist.append(player)
       
        #else:
        #    positionneeded = self.players.hash(givenposition.name)
        #    i = self.players.table.__getitem__(positionneeded)
        #    if i is not None:
        #        for _, player in i:
        #            returnablelist.append(player.name)
       
        #if returnablelist.__len__() > 0:
        #    return returnablelist
        #else:
        #    return None
        returnablelist = linked_list.LinkedList()
        if position is None:
            for j in range(PlayerPosition.__len__()):
                linklist = self.players.__getitem__(j)
                for k in range(linklist.__len__()):
                    returnablelist.append(linklist.__getitem__(k))
        else:
            linklist = self.getPositionList(position)
           
            for i in range(linklist.__len__()):
                returnablelist.append(linklist.__getitem__(i))

        if returnablelist.__len__() > 0:
            return returnablelist
        else:
            return None

    def get_statistics(self):
        """
        Get the statistics of the team

        Returns:
            statistics: The teams' statistics

        Complexity:
            Best Case Complexity: O(M * K), where k is the length of stat.name, where M refers to the the length of TeamStats or of the self.statistics attribute (proportional to each other).
            Worst Case Complexity: O(M * K), where k is the length of stat.name, where M refers to the the length of TeamStats or of the self.statistics attribute (proportional to each other).
        """
        for stat in TeamStats:
            print(f"{stat.value}: {self.statistics.__getitem__(stat.name)}")

    def get_last_five_results(self) -> Union[Collection[GameResult], None]:
        """
        Returns the last five results of the team.
        If the team has played less than five games,
        return all the result of all the games played so far.

        For example:
        If a team has only played 4 games and they have:
        Won the first, lost the second and third, and drawn the last,
        the array should be an array of size 4
        [GameResult.WIN, GameResult.LOSS, GameResult.LOSS, GameResult.DRAW]

        **Important Note:**
        If this method is called before the team has played any games,
        return None the reason for this is explained in the specefication.

        Returns:
            Collection[GameResult]: The last five results of the team
            or
            None if the team has not played any games.

        Complexity:
            Best Case Complexity: O(k), where k is the length of TeamStats.LAST_FIVE_RESULTS.name.
            Worst Case Complexity: O(K), where k is the length of TeamStats.LAST_FIVE_RESULTS.name.
        """
        results = self.statistics.__getitem__(TeamStats.LAST_FIVE_RESULTS.name)
        if results.__len__() == 0:
            return None
        else:
            return results

    def get_top_x_players(self, player_stat: PlayerStats, num_players: int) -> list[tuple[int, str, Player]]:
        """
        Note: This method is only required for FIT1054 students only!

        Args:
            player_stat (PlayerStats): The player statistic to use to order the top players
            num_players (int): The number of players to return from this team

        Return:
            list[tuple[int, str, Player]]: The top x players from this team
        Complexity:
            Best Case Complexity:
            Worst Case Complexity:
        """
        raise NotImplementedError

    def __setitem__(self, statistic: TeamStats, value: int) -> None:
        """
        Updates the team's statistics.

        Args:
            statistic (TeamStats): The statistic to update
            value (int): The new value of the statistic

        Complexity:
            Best Case Complexity: O(1), where the stat being updates is WINS, LOSSES or DRAWS and the value is 0.
            Worst Case Complexity: O(K + N), where k is the length of statistic.name, when we've searched the entire table for the slot where the data must be updated and N is the length of statistic.Name.
        """
        if statistic in (TeamStats.WINS, TeamStats.LOSSES, TeamStats.DRAWS):
            if value >= 1:
                self.statistics.__setitem__(statistic.name,(self.statistics.__getitem__(statistic.name) + 1))
                self.statistics.__setitem__(TeamStats.GAMES_PLAYED.name,(self.statistics.__getitem__(TeamStats.GAMES_PLAYED.name) + 1))
                if statistic == TeamStats.WINS:
                    result = GameResult.WIN
                elif statistic == TeamStats.LOSSES:
                    result = GameResult.LOSS
                elif statistic == TeamStats.DRAWS:
                    result = GameResult.DRAW
                self.statistics.__setitem__(TeamStats.POINTS.name, (self.statistics.__getitem__(TeamStats.POINTS.name) + result.value))
                lastres = self.statistics.__getitem__(TeamStats.LAST_FIVE_RESULTS.name)
                if lastres.__len__() >= 5:
                    lastres.serve()
                lastres.append(result)
       
        elif statistic in (TeamStats.GOALS_FOR, TeamStats.GOALS_AGAINST):
            self.statistics.__setitem__(statistic.name, self.statistics.__getitem__(statistic.name) + value)
            goalsdiff = self.statistics.__getitem__(TeamStats.GOALS_FOR.name) - self.statistics.__getitem__(TeamStats.GOALS_AGAINST.name)
            self.statistics.__setitem__(TeamStats.GOALS_DIFFERENCE.name, goalsdiff)

    def __getitem__(self, statistic: TeamStats) -> int:
        """
        Returns the value of the specified statistic.

        Args:
            statistic (TeamStats): The statistic to return

        Returns:
            int: The value of the specified statistic

        Raises:
            ValueError: If the statistic is invalid

        Complexity:
            Best Case Complexity: O(K), where k is the length of statistic.name, when the item being saught after is in the first slot of the hash table.
            Worst Case Complexity: O(K + N), where k is the length of statistic.name, when we've searched the entire table to find the item where N is the tablesize.
        """
        return self.statistics.__getitem__(statistic.name)

    def __len__(self) -> int:
        """
        Returns the number of players in the team.

        Complexity:
            Best Case Complexity: O(1), just returning a value.
            Worst Case Complexity: O(1), just returning a value.
        """
        return self.Player_count
   
    def __le__(self, other: Team) -> bool:
        """
        handles the situation where 2 Team values must be compared using <=


        Complexity:
        Best Case Complexity: O(1), just returning a value. (ignoring cost of comparison)
        Worst Case Complexity: O(1), just returning a value. (ignoring cost of comparison)
        """
        return self.name <= other.name
   
    def getPositionList(self, position: PlayerPosition) -> linked_list.LinkedList:
        """
        Checks which of the positions is present in the given input

        Args:
            position (PlayerPosition): The position being checked.

        Complexity:
        Best Case Complexity: O(1), when the position is GOALKEEPER, hence only the first value in self.players need be checked.
        Worst Case Complexity: O(N), where N is the length of self.players (assuming non constant), when the position is STRIKER, hence all positions in self.players will be checked before returning.
        """
        if position == PlayerPosition.GOALKEEPER:
            linklist = self.players.__getitem__(PlayerPositionInt.GOALKEEPER.value)
        elif position == PlayerPosition.DEFENDER:
            linklist = self.players.__getitem__(PlayerPositionInt.DEFENDER.value)
        elif position == PlayerPosition.MIDFIELDER:
            linklist = self.players.__getitem__(PlayerPositionInt.MIDFIELDER.value)
        elif position == PlayerPosition.STRIKER:
            linklist = self.players.__getitem__(PlayerPositionInt.STRIKER.value)
        else:
            raise KeyError("Player not in a valid position")
       
        return linklist

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the team object.

        Complexity:
            Analysis not required.
        """
        return ""

    def __repr__(self) -> str:
        """Returns a string representation of the Team object.
        Useful for debugging or when the Team is held in another data structure."""
        return str(self)
