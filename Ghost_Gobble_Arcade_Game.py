def eat_ghost(powerPelletActive, touchingGhost):
    if powerPelletActive is True and touchingGhost is True:
        return True
    else:
        return False

print(eat_ghost(False, False))

def score(touchingPellet, touchingDot):
    if touchingPellet is True or touchingDot is True:
        return True
    else:
        return False

print(score(False, False))

def lose(powerPelletActive, touchingGhost):
    if powerPelletActive is False and touchingGhost is True:
        return True
    else:
        return False
        

print(lose(True, False))

def win(eatenAllDots, powerPelletActive, touchingGhost):
    if eatenAllDots is True and powerPelletActive is True and touchingGhost is True:
        return True
    else:
        if eatenAllDots is True and powerPelletActive is True and touchingGhost is False:
            return True
        else:
            if eatenAllDots is True and powerPelletActive is False and touchingGhost is False:
                return True
            else:
                if eatenAllDots is True and powerPelletActive is False and touchingGhost is True:
                    return False
                else:
                    if eatenAllDots is False and powerPelletActive is True and touchingGhost is True:
                        return False
                    else:
                        if eatenAllDots is False and powerPelletActive is True and touchingGhost is False:
                            return False

print(win(True, True, False))