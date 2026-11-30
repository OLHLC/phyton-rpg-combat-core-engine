#create a simple logic game in open world game with phyton
#lets start with bosses
import random
import math
import time

class Boss:
     def __init__(self):
         self.name = "THE TRUE SENTINEL"
         self.hp = 500000
         self.max_hp = 500000
         self.cdm =2.0 #200 %
         self.cr =0.5 #50 %
         self.base_attack =1000
         self.skill_1cd = 10
         self.last_skill1_time = time.time()
     def serang(self):
         if random.random() <= self.cr:
             attack = self.base_attack *self.cdm
             print (f"CRITICAL HIT,{attack}")
             return attack
         else:
             attack = self.base_attack
             print(f"NO CRITICAL,{attack}")
             return attack
     def skill_1(self,kena_player = True):
             stun_duration = 1.2
             knockback_status= True
             tusukan1_2 = self.base_attack*0.5*2 #50
             tusukan3 = self.base_attack*2.0#200
             total_damage = tusukan1_2 + tusukan3
             heal = 0
             if kena_player:
                 heal = self.max_hp*0.05
                 self.hp = min(self.max_hp,self.hp + heal)
                 print(f"TOTAL DAMAGE: ,{total_damage}",f"TOTAL HEAL: , {heal}")
             else:
                 stun_duration = 0
                 knockback_status = False
                 total_damage = 0
                 heal = 0
                 print("perfect dodge")
             self.last_skill1_time = time.time()
                 
             return stun_duration,knockback_status,total_damage
         
         
sentinel = Boss()
print(f"WORLD BOSS =, {sentinel.name}")
print(f"HP =,{sentinel.hp}",f" ATTACK =,{sentinel.base_attack}")


for i in range(25):
         if time.time() - sentinel.last_skill1_time >= sentinel.skill_1cd:
             sentinel.skill_1(random.choice([True,False]))
         else:
             sentinel.serang()
         time.sleep(0.9)
#day1 = basic logic boss


         
 
      
     
     
