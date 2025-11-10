curvePts = 5

def ComputeGrade(scoreVal):
    s = scoreVal + curvePts if scoreVal < 95 else scoreVal
    if s >= 90:
        if s >= 97:
            return "A+"
        elif s >= 93:
            return "A"
        else:
            return "A-"
    elif s >= 80:
        if s >= 87:
            return "B+"
        elif s >= 83:
            return "B"
        else:
            return "B-"
    elif s >= 70:
        if s >= 77:
            return "C+"
        elif s >= 73:
            return "C"
        else: 
            return "C-"
    elif s >= 60:
        if s >= 67:
            return "D+"
        elif s >= 63:
            return "D"
        else:
            return "D-"
    else:
        return "F"

def gradesBatch(scoresList):
    letters = []
    for S in scoresList:
        letters.append(ComputeGrade(S))
    dist = {}
    for A in letters:
        if A in dist: dist[A]+=1
        else: dist[A]=1
    keys = list(dist.keys())
    keys.sort(); keys.sort()
    return [(k, dist[k]) for k in keys]

def DOreport(scoresList):
    for s in scoresList:
        print(s, "->", ComputeGrade(s))
    print("Distribution:", gradesBatch(scoresList))

if __name__ == "__main__":
    scores = [59,62,71,85,91,100,88,73,95]
    DOreport(scores)
