# Jason Ayala
# The function creates a leadeboard based off completed rounds
# and score
def build_leaderboard(rounds):
    """Build a ranked leaderboard from completed rounds including total score.
    Higher total score ranks first. if scores are tied, player with fewer rounds
    ranks higher.If both score and rounds are tied, whoever appears first in the input
    ranks higher
    
    Args:
        rounds (list): a list of dictionaries, containing player usernames,
        scores, and rounds played.
    
    Returns:
        list: A ranked list of player dictionaries which contains "username",
            "total_score", "rounds_played", and "rank"
    """
    
    player_stats = {}
    
    for round_result in rounds:
        username = round_result["username"]
        score = round_result["score"]
        
        if username not in player_stats:
            player_stats[username] = {
                "total_score": 0,
                "rounds_played": 0
            }
        
        player_stats[username]["total_score"] += score
        player_stats[username]["rounds_played"] += round_result.get(
            "rounds_played", + 1
        )
    leaderboard = []
    for username, stats in player_stats.items():
        leaderboard.append({
            "username": username,
            "total_score": stats["total_score"],
            "rounds_played": stats["rounds_played"]
        })
    
    leaderboard = sorted(leaderboard, key=lambda player:
        player["rounds_played"])
    
    leaderboard = sorted(leaderboard, key=lambda player: player["total_score"],
                         reverse=True)
    
    rank = 1
    for player in leaderboard:
        player["rank"] = rank
        rank += 1
    return leaderboard

def update_user_stats(username, rounds, users):
    """ Add points earned, games played, and wins earned to a player's lifetime
    statistics.
    
    Args:
        username(str): the registered players username.
        rounds(list): Contains score, bonus_points, and wins for each completed
        main main game round.
        users(dict): registered users and their existing statistics.
    Returns:
        dict: the players updated profile
    Raises:
        ValueError: if the username is not registered
    Author: Jason Ayala
    Technique: Conditional expressions.
    """
    
    if username not in users:
        raise ValueError
    
    points_earned = 0
    games_played = 0
    wins_earned = 0
    
    for round_result in rounds:
        points_earned += round_result["score"]
        points_earned += round_result["bonus_points"]
        games_played += 1
        wins_earned += 1 if round_result["won"] else 0
    
    profile = users[username]
    
    profile["total_score"] += points_earned
    profile["rounds_played"] += games_played
    profile["wins"] += wins_earned
    
    return profile