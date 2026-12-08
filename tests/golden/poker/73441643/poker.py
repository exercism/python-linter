def best_hands(hands):
    scores = []
    for x in hands:
        cards = x.split()
        ranks = []
        suits = []
        values = {"2":2, "3":3, "4":4, "5":5,
            "6":6, "7":7, "8":8, "9":9,
            "10":10, "J":11, "Q":12,
            "K":13, "A":14}
        for card in cards:
            ranks.append(values[card[:-1]])
            suits.append(card[-1])

        if 2 in ranks and 14 in ranks and 3 in ranks:
            idx = ranks.index(14)
            ranks[idx] = 1

        ranks.sort()

        counts = {}
        for rank in ranks:
            if rank not in counts:
                counts[rank] = 1
            else:
                counts[rank] +=1

        flush = True
        for suit in suits:
            if suit != suits[0]:
                flush = False

        straight = True
        for i in range(4):
            if ranks[i] + 1 != ranks[i+1]:
                straight = False

        frequencies = list(counts.values())
        if flush and straight:
            score = (8, max(ranks))
        elif 4 in frequencies:
            four = 0
            kicker = 0
            for rank in counts:
                if counts[rank] == 4:
                    four = rank
                else:
                    kicker = rank
            score = (7, four, kicker)
        elif 3 in frequencies and 2 in frequencies:
            three = 0
            pair = 0
            for rank in counts:
                if counts[rank] == 3:
                    three = rank
                elif counts[rank] == 2:
                    pair = rank
            score = (6, three, pair)
        elif flush:
            score = (5, sorted(ranks, reverse = True))
        elif straight:
            score = (4, max(ranks))
        elif 3 in frequencies:
            score = (3, sorted(ranks, reverse = True))
        elif frequencies.count(2) == 2:
            score = (2, sorted(ranks, reverse = True))
        elif 2 in frequencies:
            score = (1, sorted(ranks, reverse = True))
        else:
            score = (0, sorted(ranks, reverse = True))

        scores.append((x, score))
    
    highest = max(score for _,score in scores)
    winners = []
    for hand, score in scores:
        if score == highest:
            winners.append(hand)
    return winners
        
