class Human:
    def __init__(self):
        self.head=self.Head()
        self.head.talk()


    class Head:
        def __init__(self):
            self.brain = self.Brain()
            self.brain.think()
        def talk(self):
            print('human talk uisng head')
        class Brain:
            def think(self):
                print('human think using brain')

h=Human()

