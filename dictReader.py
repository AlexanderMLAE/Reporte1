import csv

dictArray = []
noReqArray = []

def readFile(): 

    with open('cursos.csv', newline='') as csvfile:

        reader = csv.DictReader(csvfile)

        for row in reader:
            dictArray.append(row)
    return 

# Find total amount

def findTotal():

    total = len(dictArray)
    print("Total of courses: ", total)

def findCreditsAverage():
    for curso in dictArray:
        creditos = curso.get('creditos')
        nombrecurso = curso.get('nombre_curso')
        print(f"El curso de {nombrecurso} tiene {creditos} créditos.")

def listaSinRequisitos():
    for curso in dictArray:
        nombrecurso = curso.get('nombre_curso')
        if curso["id_prerrequisitos"] == "0":
            noReqArray.append(nombrecurso)
    print('-----Cursos sin prerrequisitos-----') 
    for nombrecurso in noReqArray:
        print(nombrecurso)

def Promedio():
    totalcreditos=0
    for curso in dictArray:
        totalcreditos += int(curso.get('creditos'))
    promedio = totalcreditos/len(dictArray)
    print(f"El promedio de creditos es: {promedio}")


readFile()


totalCursos = findTotal()

findCreditsAverage()

Promedio()

listaSinRequisitos()