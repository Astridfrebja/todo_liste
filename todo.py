class ToDo: 
    def __init__(self): 
        self.task = []

    #legg til oppgave
    def legg_til(self, oppgave):
        self.task.append(oppgave)

    #Fjern oppgave
    def fjern(self, oppgave):
        self.task.remove(oppgave)
        

    #vis oppgaver
    def vis(self):
        for oppgave in self.task: 
            print(oppgave.navn)

    