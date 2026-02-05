import random, copy
import matplotlib.pyplot as plt
import numpy as np
import math

changesTwo = [0]
changesOne = [0]
generations = 250
iterations = 50
w, h = len(changesTwo), len(changesOne)
arg = [[0 for x in range(w)] for y in range(h)]

avg = [0,0,0]
N = 20
P = 200
MIN = -10
MAX = 10
crossOverRate = 1
tournamentSize = 17 # min 1
for changeCountOne in range (len(changesOne)):
    for changeCountTwo in range (len(changesTwo)):
        #tournamentSize = changesTwo[changeCountTwo]
        for i in range (iterations):
            population = []
            offsprings = []
            bestfitnesspopulation = []
            meanfitnesspopulation = []
            avgPerIteration = []
            MUTRATE = 0.7#changesTwo[changeCountTwo]
            MUTSTEP = 0.55#changesOne[changeCountOne]
            class individual:
                def __init__(self):
                    self.gene = [0]*N
                    self.fitness = 0

            def generateRandInd():
                for x in range (0,P):
                    tempgene = []
                    for y in range (0,N):
                        tempgene.append(random.uniform(MIN,MAX))
                    newIndividual = individual()
                    newIndividual.gene = tempgene.copy()
                    population.append(newIndividual)

            def testFunction(indiv: individual):
                util = 0
                for i in range (1,N):
                    util = util + i * (2 * (indiv.gene[i] ** 2) - indiv.gene[i-1]) ** 2
                return (indiv.gene[0] - 1) ** 2  + util


            def testFunction2(indiv):
                utility = 0
                temp = 0
                for i in range(1,N):
                    temp = ( (2*(indiv.gene[i]*indiv.gene[i])) - indiv.gene[i-1])
                    temp = temp * temp
                    utility = utility +  (i * temp)
                temp = indiv.gene[0] - 1
                temp = temp * temp
                utility = utility + temp
                return utility

            #tournament selection:
            def rouletteNew():
                for i in range(0,P):
                    tournamentBracket = {}
                    for x in range (tournamentSize):
                        bufferInd = copy.deepcopy(population[random.randint(0,P-1)])
                        tournamentBracket[bufferInd.fitness] = bufferInd
                    smallKey = min(tournamentBracket)
                    offsprings.append(tournamentBracket[smallKey])

            def roulette():
                for i in range(0,P):
                    parent1 = random.randint(0,P-1)
                    child1 = copy.deepcopy(population[parent1])
                    parent2 = random.randint(0,P-1)
                    child2 = copy.deepcopy(population[parent2])
                    if child1.fitness < child2.fitness:
                        offsprings.append(child1)
                    else:
                        offsprings.append(child2)

            def testPopulation():
                index = 0
                for x in population:
                    #x.fitness = testFunction(x)
                    x.fitness = testFunction2(x)

            def viewNCompare():
                index = 1
                average = 0
                childavg = 0
                bestone = offsprings[0].fitness
                for a in population:
                    #print(f"No.{index} - Gene: {a.gene}. Fitness {a.fitness}")
                    average += a.fitness
                    index += 1

                #print(f"Old: Total Population Fitness: {average}")

                index = 1
                for x in offsprings:
                    #print(f"No.{index} - Gene: {x.gene}. Fitness {x.fitness}")
                    childavg += x.fitness
                    index += 1
                    if x.fitness < bestone:
                        bestone = x.fitness
                meanfitnesspopulation.append(childavg / len(offsprings))
                bestfitnesspopulation.append(bestone)
                #print(f"New: Total Offsprings Fitness: {childavg}")
                #print("---")
                if average == childavg:
                    return 10000
            #crossover:
            def recombine():
                toff1 = individual()
                toff2 = individual()
                temp = individual()
                for i in range (0,P,2):
                    if (random.random() < crossOverRate):
                        toff1 = copy.deepcopy(offsprings[i])
                        toff2 = copy.deepcopy(offsprings[i+1])
                        temp = copy.deepcopy(offsprings[i])
                        #choose a rand number to cross over between the two genes and replace
                        crosspoint = random.randint(1,N)
                        for j in range (crosspoint, N):
                            toff1.gene[j] = toff2.gene[j]
                            toff2.gene[j] = temp.gene[j]
                        offsprings[i] = copy.deepcopy(toff1)
                        offsprings[i+1] = copy.deepcopy(toff2)

            def uniform_crossover():
                toff1 = individual()
                toff2 = individual()
                temp = individual()
                for i in range (0,P,2):
                    toff1 = copy.deepcopy(offsprings[i])
                    toff2 = copy.deepcopy(offsprings[i+1])
                    temp = copy.deepcopy(offsprings[i])
                    #choose a rand number to cross over between the two genes and replace
                    for j in range (N):
                        crosspoint = random.randint(1,N)
                        if crosspoint >= 0.5:
                            toff1.gene[j] = toff2.gene[j]
                            toff2.gene[j] = temp.gene[j]
                    offsprings[i] = copy.deepcopy(toff1)
                    offsprings[i+1] = copy.deepcopy(toff2)

            def mutate():
                for i in range(0,P):
                    newind = individual()
                    newind.gene = []
                    for j in range (0, N):
                        gene = offsprings[i].gene[j]
                        mutprob = random.random()
                        if mutprob < MUTRATE:
                            alter = random.uniform(-MUTSTEP, MUTSTEP)
                            gene = gene + alter
                            if (gene > MAX):
                                gene = MAX
                            elif gene < MIN:
                                gene = MIN
                        newind.gene.append(gene)
                    offsprings[i] = copy.deepcopy(newind)
                    offsprings[i].fitness = copy.deepcopy(testFunction(offsprings[i]))

            generateRandInd()
            for x in range (generations):
                testPopulation()
                rouletteNew()
                varz = viewNCompare()
                #recombine()
                uniform_crossover()
                mutate()
                for ind in range (0, len(population)):
                    population[ind] = copy.deepcopy(offsprings[ind])
                offsprings = []
            avgPerIteration.append(round(bestfitnesspopulation[len(bestfitnesspopulation) - 1],2))
        for y in avgPerIteration:
                arg[changeCountOne][changeCountTwo] += y
        arg[changeCountOne][changeCountTwo] /= len(avgPerIteration)

            #plt.plot(bestfitnesspopulation, label = "best", linestyle = "-.")
            #plt.plot(meanfitnesspopulation, label = "mean", linestyle = ":")
            #plt.legend()
            #plt.show()

# this is to print all the outputs in an easy way to copy them to excel
bigger = len(changesOne)
if (len(changesOne) < len(changesTwo)):
    bigger = len(changesTwo)
for x in range(len(changesOne)):
    print(*arg[x], sep = " ")