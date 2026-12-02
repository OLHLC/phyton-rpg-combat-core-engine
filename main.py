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
         self.base_attack =2000
         self.skill_1cd = 10
         self.last_skill1_time = time.time()
         self.skill_2cd = 20
         self.last_skill2_time = time.time()
         self.ultimate_cd = 30
         self.last_ultimate_time = time.time()
         self.defend = 2000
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
     def skill_2(self,kena_player = True):
              bleed_duration = 5.0
              bleed_interval = 0.25
              bleed_damage = 75
              
              start = time.time()
              
              bleed_end = start + bleed_duration
              tick_bleed_tick = start + bleed_interval
              bleed_total_damage = bleed_damage*(bleed_duration/bleed_interval)
              
              stun_duration = 2.0
              stun_end = start + stun_duration
              pukulan_berat = self.base_attack*self.cdm+(self.max_hp*0.05)
              total_damage2 = pukulan_berat + bleed_total_damage
              
              defend_up = 0
              if kena_player:
                  defend_up = self.defend*(self.base_attack*0.05)
                  print(f"TOTAL DAMAGE: {total_damage2}")
              self.last_skill2_time = time.time()
              return total_damage2,stun_duration,defend_up
              
     def ultimate(self,kena_player = True):
          start = time.time()
          stun_duration = 4.0
          stun_end = start + stun_duration
          stun_peluang = random.randint(1,100)
          if stun_peluang >=70:
                  stun_duration += 1.0
                  kena_player = True
                  self.base_attack += 40
                  
          elif stun_peluang ==50:
                  stun_duration += 0.5
                  kena_player = True
                  
                  if random.random() >= self.cr:
                     self.base_attack += 30
                  else:
                     self.base_attack +=0
          else:
               stun_duration += 0
               kena_player = True
               self.base_attack += 0
          
          ultimate_damage = self.base_attack*self.cdm + (self.max_hp*0.05)
          one_shoot_kill = self.max_hp
          one_shoot_kill_chance = random.randint(1,1000)
          player_dodge = random.choice([True,False])
          
          if one_shoot_kill_chance == 1:
       
              if player_dodge == True :
                  print("PERFECT DODGE")
                  kill_dmg = 0
              else:
                   print("YOU DIED  == ONE SHOOT==")
                   kill_dmg = one_shoot_kill
          else:
              print("FAILED TO ATTEMPT")
              kill_dmg = 0
              
          self.last_ultimate_time = time.time()
              
          return ultimate_damage,stun_duration,kena_player,kill_dmg
              
              
              
              
              
              
          
               
                     
                     
                  
                  
              
                 
              
                  
         
         
sentinel = Boss()
print(f"WORLD BOSS =, {sentinel.name}")
print(f"HP =,{sentinel.hp}",f" ATTACK =,{sentinel.base_attack}")


arena_time = 5*60
start_time = time.time()

while time.time() - start_time < arena_time:
         current_time = time.time()
         
         if current_time - sentinel.last_skill1_time >= sentinel.skill_1cd:
             kena = random.choice([True,False])
             print(f"SKILL1 ACTIVE")
             sentinel.skill_1(kena_player = kena)
       
         elif current_time - sentinel.last_skill2_time >= sentinel.skill_2cd :
             kena =random.choice([True,False])
             print(f"SKILL2 ACTIVE,DMG")
             sentinel.skill_2(kena_player = kena)
             
         elif current_time - sentinel.last_ultimate_time >= sentinel.ultimate_cd:
             kena = random.choice([True,False])
             ultimate_damage,stun_duration,kena_player,kill_dmg = sentinel.ultimate(kena_player = kena)
             print(f"ULTIMATE ACTIVE : ,{ultimate_damage}")
         else:
             print(f"NORMAL ATTACK")
             sentinel.serang()  
                  
             time.sleep(0.3)
             
             
            
         
         
 
      
     
     
