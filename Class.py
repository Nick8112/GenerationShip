import numpy as np
from dataclasses import dataclass, field
import random
import matplotlib.pyplot as plt
import sys
import time
from statistics import NormalDist


BANNER = r"""
        /\
       /  \
      | () |
      |    |
     /|    |\
    /_|____|_\
      /_||_\

  =========================
  ||    WELCOME ABOARD   ||
  =========================
"""
Fail1 = r"""  =========================
  ||    THE CREW HAS DIED  ||
  =========================
  """

Fail = r""" _______ _________ _______  _______ _________ _______  _          _______  _______ _________ _        _______  ______  
(       )\__   __/(  ____ \(  ____ \\__   __/(  ___  )( (    /|  (  ____ \(  ___  )\__   __/( \      (  ____ \(  __  \ 
| () () |   ) (   | (    \/| (    \/   ) (   | (   ) ||  \  ( |  | (    \/| (   ) |   ) (   | (      | (    \/| (  \  )
| || || |   | |   | (_____ | (_____    | |   | |   | ||   \ | |  | (__    | (___) |   | |   | |      | (__    | |   ) |
| |(_)| |   | |   (_____  )(_____  )   | |   | |   | || (\ \) |  |  __)   |  ___  |   | |   | |      |  __)   | |   | |
| |   | |   | |         ) |      ) |   | |   | |   | || | \   |  | (      | (   ) |   | |   | |      | (      | |   ) |
| )   ( |___) (___/\____) |/\____) |___) (___| (___) || )  \  |  | )      | )   ( |___) (___| (____/\| (____/\| (__/  )
|/     \|\_______/\_______)\_______)\_______/(_______)|/    )_)  |/       |/     \|\_______/(_______/(_______/(______/ 
"""




win = r""" _______ _________ _______  _______ _________ _______  _          _______           _______  _______  _______  _______  _______   
(       )\__   __/(  ____ \(  ____ \\__   __/(  ___  )( (    /|  (  ____ \|\     /|(  ____ \(  ____ \(  ____ \(  ____ \(  ____ \  
| () () |   ) (   | (    \/| (    \/   ) (   | (   ) ||  \  ( |  | (    \/| )   ( || (    \/| (    \/| (    \/| (    \/| (    \/  
| || || |   | |   | (_____ | (_____    | |   | |   | ||   \ | |  | (_____ | |   | || |      | |      | (__    | (_____ | (_____   
| |(_)| |   | |   (_____  )(_____  )   | |   | |   | || (\ \) |  (_____  )| |   | || |      | |      |  __)   (_____  )(_____  )  
| |   | |   | |         ) |      ) |   | |   | |   | || | \   |        ) || |   | || |      | |      | (            ) |      ) |  
| )   ( |___) (___/\____) |/\____) |___) (___| (___) || )  \  |  /\____) || (___) || (____/\| (____/\| (____/\/\____) |/\____) |  
|/     \|\_______/\_______)\_______)\_______/(_______)|/    )_)  \_______)(_______)(_______/(_______/(_______/\_______)\_______)  
"""
win2 = r"""                                                                                                                              
  ====================================
  ||   THE CREW HAS ARRIVED SAFELY  ||
  ====================================
"""








Timer1 = r"""   =========================
  ||    THREE  ||
  =========================
  """
Timer2 = r"""  =========================
  ||    TWO   ||
  =========================
"""
Timer3 = r"""
  =========================
  ||    ONE  ||
  =========================
"""
Launch = r"""
  =========================
  ||    LAUNCH!!   ||
  =========================
"""



EXPLOSION = r"""
        .     *      \   |   /      *     .
   *       .     \    \  |  /    /      .      *
               .-~~~~~~~~~~~~~~~~-.
    -------   (     B O O M ! !     )   -------
               '-~~~~~~~~~~~~~~~~-'
     .       /    /    /      \    \    \      .
                  *    |/\/\|     *
                       | () |
                       |    |
                      /|    |\
                     /_|____|_\
                       /_||_\
                        *~~*
"""
EXPLOSION2 = r"""                                                                                                                              
  =============================
  ||   CATASTROPHIC FAILURE  ||
  =============================
"""








Start = [Timer1, Timer2, Timer3, Launch]
@dataclass
class Person:

	age: int
	job: str
	partnered: bool = False # I will implement a way for partnered people to "remain" with their spouse throughout their life eventually 
	alive: bool = True
	sick: bool = False
	time_sick: int = 0 
	sex: bool = field(default_factory=lambda: random.choice([True,False])) #True = male, fix later
	
	
	
	def age_one_year(self):
	
		self.age += 1






class Simulation:
	
	def __init__(self, population, voyage_time, min_start_age = 18, max_start_age = 45):
	
		self.people = []
		self.year = 0
		self.min_start_age = min_start_age
		self.max_start_age = max_start_age
		self.voyage_time = voyage_time
		self.population = population
	
		
		if population == 0:
			print("Cannot launch with no crew")
			sys.exit(1)
		if population == 1:
			print("Need at least one Male and one Female to launch") 
			sys.exit(1)
		
		for _ in range(population):
			
			roll = random.random()
			if roll <= 0.25:   # only  25% of people will have this job to start
				start_age = random.randint(min_start_age, max_start_age) #only people of this age range qualify to board the ship at first
				new_person = Person(start_age, job = "Farmer")
			
			elif 0.25 < roll <=0.5:
				start_age = random.randint(min_start_age, max_start_age)
				new_person = Person(start_age, job = "Maintenance")
			
			elif 0.5 < roll <=0.75:
				start_age = random.randint(min_start_age, max_start_age)
				new_person = Person(start_age, job = "Medical")
			
				
			else:
				start_age = random.randint(min_start_age, max_start_age) 
				new_person = Person(start_age, job = "None")
				
			self.people.append(new_person)
			
		
		self.ship = Ship(population)
						
				
		
	def living_people(self):
	
		living_people = []
		
		for person in self.people:
			if person.alive == True:
				living_people.append(person)
		return living_people
	
	
	def dead_people(self):
		dead_people = []
		for person in self.people:
			if person.alive == False:
				dead_people.append(person)
		return dead_people
		
				
		
		
	
	def death_check(self, hunger):
		
		
		# Gompertz–Makeham law of mortality
		alpha = 3E-5
		beta = 0.099
		lamb = hunger + 4E-4 #if lambda ever = 1, certain death for everyone
		
		
		
		
		deaths = 0
		for person in self.living_people():
			mortality_rate = alpha * (np.exp(beta * person.age)) + lamb #Death based on age, lambda is outside influence
			survival_chance = random.random()                         
			if mortality_rate >= survival_chance:
				person.alive = False
				deaths += 1
		return deaths
					
		
		
		
		
	def averages(self):
		
		age_count = 0
		death_age_count = 0
		
		for person in self.living_people():
			current_age = person.age
			age_count += current_age
			
		for person in self.dead_people():
			death_age = person.age
			death_age_count += death_age
				
			
		if len(self.living_people()) != 0:
			average_age = age_count/len(self.living_people())
		elif len(self.living_people()) == 0:
			average_age = None
		
		if len(self.dead_people()) != 0:	
			average_death_age = death_age_count/len(self.dead_people())
		elif len(self.dead_people()) == 0:
			average_death_age = None
			
			
		return average_age, average_death_age
	

	
	def sort_by_sex(self):   
		
		male = []
		female = [] 
		
		for person in self.people:
			if person.sex == True:
				male.append(person)
			elif person.sex == False:
				female.append(person)
		return male, female

	
	
	
	def birth_candidates(self):     #match people of similar ages
	
		male_parents = []
		female_parents = []	
			
		for person in self.living_people():
			if 18 <= person.age <= 50 and person.sex == True:
				male_parents.append(person)
			elif 18 <= person.age <= 50 and person.sex == False:
				female_parents.append(person)
		
		def person_age(person):
			age = person.age
			return age
			
			
			
		
		male_parents = sorted(male_parents, key=person_age)
		female_parents = sorted(female_parents, key=person_age)
		
		
		
		return male_parents, female_parents
	
	def birth_rate(self):	
		
		birth_rates = []
		
		for mom in self.birth_candidates()[1]:           # these birthrates add to about 2.1 about replacement rate with infant death into account
			if 18 <= mom.age <= 20:
				fertility_rate = 0.052
				birth_rates.append(fertility_rate)
			elif 20 < mom.age <= 28:
				fertility_rate = 0.111
				birth_rates.append(fertility_rate)
			elif 28 < mom.age <= 35:
				fertility_rate = 0.074
				birth_rates.append(fertility_rate)
			elif 35 < mom.age <= 45:
				fertility_rate = 0.053
				birth_rates.append(fertility_rate)
			elif 45 < mom.age <= 50:
				fertility_rate = 0.001
				birth_rates.append(fertility_rate)
		
			
		return birth_rates                  # I only want couples to be able to have kids, not random birth
	
	def birth_check(self):
	
		family_list = zip(self.birth_candidates()[0], self.birth_candidates()[1], self.birth_rate(), strict = False )
		
		family_rates = [item[2] for item in family_list] #grab the mom
		
		births = 0
		
		infant_death_chance = 0.4  #about average infant mortality rate for developed countries 
		
		for rate in family_rates:
			roll = random.random()
			if roll <= rate:
				births +=1
		
		for _ in range(births):
			roll = random.random()
			if (infant_death_chance/100) < roll:
				baby = Person(0, job = "None")
			
			elif (infant_death_chance/100) >= roll:
				baby = Person(0, alive = False, job = "None")
			self.people.append(baby)
		
		return births
		
		
		
	
	def step(self):
		
		
		self.year += 1
		
		for person in self.living_people():
			person.age_one_year()
		
		
		Year_births = self.birth_check()
		
		sick_crew = self.ship.sick_check(self.living_people())
		
		doctors, sick_deaths = self.ship.medical_staff(self.living_people(), sick_crew)
		
		farmers, food = self.ship.farming(self.living_people())
		
		hunger = self.ship.food_consume(len(self.living_people())) 
		
		#self.ship.maintenance(self.living_people())
		
		self.ship.degrade_ship()
		
		maintenance = self.ship.maintenance(self.living_people())
		
		Year_deaths = self.death_check(hunger) + sick_deaths
		

		
		
		
		return Year_births, Year_deaths, farmers, food, maintenance, doctors, sick_deaths
							
			
	def run(self):
	
		print(f"Crew: {self.population} ({len(self.sort_by_sex()[0])} Males, {len(self.sort_by_sex()[1])} Females) | Voyage: {self.voyage_time} years\n")
		population_over_time = []
		births = []
		deaths = []
		farmer_num =[]
		maint_num =[]
		medical_num = []
		sick_deaths =[]
		time.sleep(2)
		
		for i in range(4):
			print(Start[i])
			
			time.sleep(1)
		time.sleep(1)
		
		for _ in range(self.voyage_time):
			year_births, year_deaths, farmers, food, maint, docs, sick = self.step()
			births.append(year_births)
			living = self.living_people()
			living_count = len(living)
			farmer_count = len(farmers)
			farmer_num.append(farmer_count)
			maint_count = len(maint)
			maint_num.append(maint_count)
			doc_count = len(docs)
			medical_num.append(doc_count)
			population_over_time.append(living_count)
			death_count = len(self.dead_people())
			deaths.append(year_deaths)
			
			
			
			if self.averages()[1] == None: #ill figure out how I want to handle this case later
				pass
			elif self.averages()[1] != None:
				avg_dead = int(self.averages()[1])
			
			if self.averages()[0] == None: #ill figure out how I want to handle this case later
				pass
			elif self.averages()[0] != None:
				avg_living = int(self.averages()[0])
			
		
			if self.year % 1 == 0:
			
				print(f"{self.year} years after departure: There are {living_count} people living, and {death_count} have died.")
				if self.averages()[1] == None:
					print("No one has died.")
				elif avg_dead != None:
					print(f"The average age is {avg_living}, the average age of death is {avg_dead}")
				print(f"{year_births} babies were born this year!")
				print(f"The ships condition is {self.ship.condition}")
				print(f"{sick} have died due to disease\n")
				
				
			if len(living) == 0:
				print(Fail1)
				print(Fail)
				times = np.linspace(0, self.year,len(population_over_time))
				plt.plot(times, population_over_time, label = "Total Population")
				plt.plot(times, farmer_num, label = "Farmers")
				plt.plot(times, maint_num, label = "Maintenance")
				plt.plot(times, medical_num, label = "Medical Staff")
				plt.ylabel("Crew Population")
				plt.xlabel("Years")
				plt.grid(True) 
				plt.legend()                                     #I like graphs
				plt.show()
				plt.plot(times, births, label = "Births")
				plt.plot(times, deaths, label = "Deaths")
				plt.ylabel("Number per Year")
				plt.xlabel("Years")
				plt.legend()
				plt.grid(True)
				plt.show()
		
				sys.exit(1)
		
			
			if self.ship.condition <= 0:
				print(EXPLOSION2)
				print(EXPLOSION)
				times = np.linspace(0, self.year,len(population_over_time))
				plt.plot(times, population_over_time, label = "Total Population")
				plt.plot(times, farmer_num, label = "Farmers")
				plt.plot(times, maint_num, label = "Maintenance")
				plt.plot(times, medical_num, label = "Medical Staff")
				plt.ylabel("Crew Population")
				plt.xlabel("Years")
				plt.grid(True) 
				plt.legend()                                     #I like graphs
				plt.show()
				plt.plot(times, births, label = "Births")
				plt.plot(times, deaths, label = "Deaths")
				plt.ylabel("Number per Year")
				plt.xlabel("Years")
				plt.legend()
				plt.grid(True)
				plt.show()
				sys.exit(1)
				
				
			
		if self.year == self.voyage_time:
			print(win2)
			print(win)
		
			
			
		
			
			
		times = np.linspace(0, self.voyage_time,len(population_over_time))
		plt.plot(times, population_over_time, label = "Total Population")
		plt.plot(times, farmer_num, label = "Farmers")
		plt.plot(times, maint_num, label = "Maintenance")
		plt.plot(times, medical_num, label = "Medical Staff")
		plt.ylabel("Crew Population")
		plt.xlabel("Years")
		plt.grid(True) 
		plt.legend()                                     #I like graphs
		plt.show()
		plt.plot(times, births, label = "Births")
		plt.plot(times, deaths, label = "Deaths")
		plt.ylabel("Number per Year")
		plt.xlabel("Years")
		plt.legend()
		plt.grid(True)
		plt.show()
		
		


class Ship:
	def __init__(self, initial_crew):
	
		
		self.food = 100 * initial_crew # 100 food units per inital crew member 
		
		self.condition = 100
	
	
	
	
	
	
	def sick_check(self,crew):
		
		sick_crew = []
		sick_chance = 0.01 # people have a 1% to get seriously ill each year
		for person in crew:
			if person.sick == True:
				sick_crew.append(person)
				person.time_sick += 1
				
			elif person.sick == False:
				roll = random.random()	
				if roll < sick_chance:
					person.sick = True
					person.time_sick += 1
					sick_crew.append(person)
		return sick_crew
				
		
		
		
		
	def medical_staff(self,crew, sick_crew):
		
		dist = NormalDist(mu=3, sigma = 1.4) #normal distrbution for cure chance with an average of 30 years old
		workers = []
		deaths = 0
		for person in crew:
			if 18 <= person.age < 60 and person.job == "Medical" and person.sick == False:  #grab current maintenance and have chance hire more once they turn 18
				workers.append(person)
			if person.age == 18 and person.job == "None" and person.sick == False:
				roll = random.random()
				if roll <= 0.25: 
					person.job = "Medical"
					workers.append(person)
			if person.age >= 60 and person.job == "Medical": #Happy retirement! 
				person.job = "None"
		
		
		
		print(f'There are currently {len(workers)} Medical staff workers')
		
		medical_strength = len(workers)/len(crew) # medical staff need to service everyone, not just the very sick
		
		for person in sick_crew:

			roll = random.random()
			cure_chance =  1 - (dist.cdf(person.age/10) - medical_strength) 
			if roll < cure_chance:
				person.sick = False
				person.time_sick = 0
		
		sick_crew = [person for person in sick_crew if person.sick == True]
		
			
		for person in sick_crew:
			survival_chance = 1 - (person.age * (1 + (person.time_sick/10))/100) + medical_strength
			roll = random.random()
			if roll > survival_chance:
				person.alive = False     #If you are very sick, there is a chance of you dying every year
				deaths += 1
			
		
			
		return workers, deaths
		
	
		
	
	
	def farming(self, crew):
		
		workers = []
		for person in crew:
			if 18 <= person.age < 60 and person.job == "Farmer" and person.sick == False:  #grab current farmers and have chance hire more once they turn 18
				workers.append(person)
			if person.age == 18 and person.job == "None" and person.sick == False:
				roll = random.random()
				if roll <= 0.33:
					person.job = "Farmer"
					workers.append(person)
			if person.age >= 60 and person.job == "Farmer": #Happy retirement! 
				person.job = "None"
				

		
		print(f'There are currently {len(workers)} Farmers working')
		
		harvest = len(workers) * 150 # enough food to sustain crew
		
		self.food += harvest
		
		print(f"There is {self.food} food")	
		
		return workers, self.food
		
		
	def food_consume(self, crew):
		
		food_needed = 20 * crew # the crew eats food at a rate of 20 food units per year to be healthy
		
		feed_index = self.food / food_needed # zero means no stock, high numbers mean people are eating well
		
		if feed_index > 1:          #people dont eat more than they need
			feed_index = 1  
		
		self.food -= food_needed * feed_index # people can only eat based on available food
		
		print(f"There is {self.food} after eating")
		
		
		return 1 - feed_index	# a value of 0 adds nothing to the death probability 
	
	
	def degrade_ship(self):
		
		self.condition -= 5
		
		
		
		
		
	def maintenance(self, crew): 
	
		workers = []
		for person in crew:
			if 18 <= person.age < 60 and person.job == "Maintenance" and person.sick == False:  #grab current maintenance and have chance hire more once they turn 18
				workers.append(person)
			if person.age == 18 and person.job == "None" and person.sick == False:
				roll = random.random()
				if roll <= 0.5: 
					person.job = "Maintenance"
					workers.append(person)
			if person.age >= 60 and person.job == "Maintenance": #Happy retirement! 
				person.job = "None"
		
 
		
		
		print(f'There are currently {len(workers)} Maintenance workers')
		
		
		if len(workers)/len(crew) >= 0.10:
			repair = 6
		elif 0.07 <= len(workers)/len(crew) < 0.10:
			repair = 5
		elif 0.05 <= len(workers)/len(crew) < 0.07:
			repair = 4
		elif 0.03 <= len(workers)/len(crew) < 0.05:
			repair = 3
		elif 0.01 <= len(workers)/len(crew) < 0.03:
			repair = 2
		elif 0 <= len(workers)/len(crew) < 0.01 :
			repair = 0
		
		self.condition += repair 
		
		if self.condition > 100:           # 100 is mint condition 
			self.condition = 100
		
		failure_chance = 1 - np.sqrt(self.condition/100) #chance of a catastrophic failure based off ship's condition after repair
		
		roll = random.random()
		if failure_chance > roll:
			self.condition -= 5   
		
		
		
		return workers
		
		
	
		
		
		
		
		
		
	
		
		
		
		
			
	
			
if __name__ == '__main__':

	
	
	print(BANNER)
	Simulation1 = Simulation(1000, 100)
	Simulation1.run()			
		
		
			
			
		
		
		
	
		

	

