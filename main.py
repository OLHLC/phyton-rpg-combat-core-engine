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
         self.bleed_end = 0
         self.build_off_hp = self.defend*5
         self.tick_bleed_tick = 0
         self.stun_end = 0
         self.poison_end = 0
         self.tick_poison_tick = 0
         self.poison_peluang_active = False
         self.enrage_mode = False
         self.environtment_effect = False
         self.waterflow_dance = False
         self.negative_effect = False
         self.lost_hp = (self.max_hp - self.hp)
         self.one_shoot_kill = False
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
             if self.enrage_mode:
                 total_damage *=2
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
              
              self.bleed_end = start + bleed_duration
              self.tick_bleed_tick = start + bleed_interval
              self.bleed_interval = bleed_interval
              self.bleed_damage = bleed_damage
              
              stun_duration = 2.0
              self.stun_end = start + stun_duration
              pukulan_berat = self.base_attack*self.cdm+(self.max_hp*0.05)
              bleed_estimasi = bleed_damage*(bleed_duration/bleed_interval)
              total_damage2 = pukulan_berat + bleed_estimasi
              if self.enrage_mode:
                  total_damage *=2    
              
              defend_up = 0
              if kena_player:
                  defend_up = self.defend*(self.base_attack*0.05)
                  self.defend += defend_up
              print(f"TOTAL DAMAGE: {total_damage2}")
              self.last_skill2_time = time.time()
              return total_damage2,stun_duration,defend_up,bleed_duration
              
     def ultimate(self,kena_player = True):
          start = time.time()
          stun_duration = 4.0
          self.stun_end = start + stun_duration
          self.stun_peluang = random.randint(1,100)#peluang menambah durasi  stun always active
          poison_duration = 3.0
          self.poison_interval = 0.25
          self.poison_start = time.time()
          self.poison_end = self.poison_start + poison_duration
          self.tick_poison_tick = self.poison_start + self.poison_interval
          self.poison_damage = 65+(self.base_attack*0.05)
          self.poison_total_damage = self.poison_damage*(poison_duration/self.poison_interval)
          self.poison_peluang_active = random.choice([True,False])
          if self.poison_peluang_active == True:
              kena_player = True
              print(f"POISONED...,{self.poison_total_damage}")
          else:
              kena_player = False
              print("POISON NOT ACTIVE")
          
          if self.stun_peluang >=70:
                  stun_duration += 1.0
                  kena_player = True
                  self.base_attack += 40
                  print(f"ACTIVE EFFECT : STUN = ,{stun_duration} ",f"BOSS BUFF : {self.base_attack}")
                  
          elif self.stun_peluang ==50:
                  stun_duration += 0.5
                  kena_player = True
                  print(f"ACTIVE EFFECT : STUN =,{stun_duration}" ,f"BOSS BUFF : ,{self.base_attack}")
                  
                  if random.random() >= self.cr:
                     self.base_attack += 30
                  else:
                     self.base_attack +=0
          else:
               stun_duration += 0
               kena_player = True
               self.base_attack += 0
               print(f"NO MORE BUFF AND NORMAL STUN")
           
            
            
          
          ultimate_damage = self.base_attack*self.cdm + (self.max_hp*0.05)
          if self.enrage_mode :
              total_damage *= 2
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
              
          return ultimate_damage,stun_duration,kena_player,kill_dmg,poison_duration
    
     def buff (self):
      if self.hp <= (self.max_hp * 0.7):
        self.base_attack += 40
        self.cr += 0.5
        self.defend = (self.defend * 0.005) + self.defend
        self.hp = self.hp - (self.hp*0.025) 
       
        return f"BUFF ACTIVE " , f"BASE ATTACK : {self.base_attack} | CR : {self.cr},| DEFEND : {self.defend} | HP : {self.hp}"
      return "NO BUFF"
      
      
     def new_mode(self):
      if self.hp <= (self.max_hp*0.5) and not self.enrage_mode:
          self.enrage_mode = True
          self.base_attack = (self.base_attack *2)
          self.cr = (self.cr*0.25) + self.cr
          self.cdm += 100
          self.defend =(self.defend * 0.5 )+ self.defend
          self.skill_1cd -= 3
          self.skill_2cd -=4
          self.ultimate_cd -=4
          return True
      return False
      
      def waterflow_dance(self):
          self.base_attack *= 2.5
          for i in range (4):
              self.serang()
          for i in range (2):
             self.skill_1()
          negative_effect = True
          if negative_effect == True :
             print("negative effect has applied")
             #we'll add the class player as soon as possible .and after that  negative_status effect can be changed
             
     def crazy_1 (self):
        self.base_attack +=25
        self.defend += 20
        self.cr += random.randint(1,100)
        if self.cr >100 :
          over_cr = self.cr - 100
          self.cdm = self.cdm + over_cr
        return 
          
          
      
     
     
     
        
       
           
      
              
      
          
      
     
    
      
          
              
              
              
              
              
              
          
               
                     
                     
                  
                  
              
                 
              
                  
         
         
sentinel = Boss()
print(f"WORLD BOSS =, {sentinel.name}")
print(f"HP =,{sentinel.hp}",f" ATTACK =,{sentinel.base_attack}")


arena_time = 5*60
start_time = time.time()

while time.time() - start_time < arena_time:
         current_time = time.time()
         elapsed_time = time.time() - start_time
         if elapsed_time > (arena_time - 120):
             sentinel.crazy_1()
             print("BOSS CRAZY !!!")
         if elapsed_time >= arena_time:
             if sentinel.one_shoot_kill == False :
                 sentinel.one_shoot_kill = True
                 sentinel.base_attack = sentinel.max_hp
                 print( "TIME IS UP  YOU DIED")
             
         
         if sentinel.buff ():
             pass
             
         if sentinel.new_mode():
             print("BOSS ENTERED ENRAGE MODE")
             if sentinel.enrage_mode == True and sentinel.hp <= (sentinel.max_hp *0.3):
                 sentinel.environtment_effect = True
                 if sentinel.environtment_effect == True and sentinel.waterflow_dance == False:
                     sentinel.waterflow_dance = True
                     
                     
                 sentinel.defend *= 1.5
                 sentinel.base_attack *= 1.5
                 sentinel.hp += (sentinel.lost_hp*0.4)
         
          
         
         
         if current_time <= sentinel.bleed_end:
             if current_time >= sentinel.tick_bleed_tick:
                 print(f"BLEED TICK !,{sentinel.bleed_damage} HP")
                 sentinel.tick_bleed_tick += sentinel.bleed_interval
                 
         if sentinel.poison_peluang_active and current_time  <= sentinel.poison_end :
             if current_time >= sentinel.tick_poison_tick:
                 print(f"POISON TICK !,{sentinel.poison_damage}HP")
                 
         
         if current_time - sentinel.last_skill1_time >= sentinel.skill_1cd:
             kena = random.choice([True,False])
             print(f"SKILL1 ACTIVE")
             sentinel.skill_1(kena_player = kena)
       
         elif current_time - sentinel.last_skill2_time >= sentinel.skill_2cd :
             kena =random.choice([True,False])
             print(f"SKILL2 ACTIVE")
             sentinel.skill_2(kena_player = kena)
             
         elif current_time - sentinel.last_ultimate_time >= sentinel.ultimate_cd:
             kena = random.choice([True,False])
             ultimate_damage,stun_duration,kena_player,kill_dmg,poison_duration = sentinel.ultimate(kena_player = kena)
             print(f"ULTIMATE ACTIVE : ,{ultimate_damage}")
         else:
             print(f"NORMAL ATTACK")
             sentinel.serang()  
                  
             time.sleep(0.3)
             
             
            
         
         
 
      
     
     
