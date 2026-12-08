class Team:
    def __init__(self, name):
        self.name = name
        self.mp = 0
        self.wins = 0
        self.draws = 0
        self.losses = 0
        self.points = 0
    def add_win(self):
        self.mp += 1
        self.wins += 1
        self.points += 3
    def add_draw(self):
        self.mp += 1
        self.draws += 1
        self.points += 1
    def add_loss(self):
        self.mp += 1
        self.losses += 1

def tally(rows):
    teams = []
    for row in rows:
        row_items = row.split(';')
        assert len(row_items) == 3
        team1_name, team2_name, result = row_items

        # add missing teams
        if not any([
            team.name == team1_name
            for team in teams
        ]):
            teams.append(Team(name=team1_name))
        if not any([
            team.name == team2_name
            for team in teams
        ]):
            teams.append(Team(name=team2_name))

        # log results
        if result == 'win':
            for team in teams:
                if team.name == team1_name:
                    team.add_win()
            for team in teams:
                if team.name == team2_name:
                    team.add_loss()
        elif result == 'loss':
            for team in teams:
                if team.name == team1_name:
                    team.add_loss()
            for team in teams:
                if team.name == team2_name:
                    team.add_win()
        elif result == 'draw':
            for team in teams:
                if team.name == team1_name:
                    team.add_draw()
            for team in teams:
                if team.name == team2_name:
                    team.add_draw()
                    
    # return results in specified format
    point_values = sorted(list(set([
        team.points for team in teams
    ])), reverse=True)
    sorted_teams = []
    for point_value in point_values:
        teams_at_point = sorted([
            team for team in teams
            if team.points == point_value
        ], key=lambda x: x.name)
        sorted_teams += teams_at_point
    ret = ["Team                           | MP |  W |  D |  L |  P"]
    for team in sorted_teams:
        if len(team.name) > 31 or len(str(team.mp)) > 3 or len(str(team.points)) > 3:
            raise ValueError("Something is too long")
        ret_str = team.name + " " * (31 - len(team.name)) + "|"
        ret_str += " " * (3 - len(str(team.mp))) + str(team.mp) + " |"
        ret_str += " " * (3 - len(str(team.wins))) + str(team.wins) + " |"
        ret_str += " " * (3 - len(str(team.draws))) + str(team.draws) + " |"
        ret_str += " " * (3 - len(str(team.losses))) + str(team.losses) + " |"
        ret_str += " " * (3 - len(str(team.points))) + str(team.points)
        ret.append(ret_str)
    return ret
        
        
