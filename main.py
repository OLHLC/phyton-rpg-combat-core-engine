#create a simple logic game in open world game with phyton
#lets start with bosses
import random
import math
import time

class Boss:
     def __init__(self):
         self.name = "THE PRIMORDIAL SENTINEL"
         self.title = "Veil of the Reluctant"
         self.show_header()
         self.hp = 5000000
         self.max_hp = 5000000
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
         self.negative_effect = False
         self.lost_hp = (self.max_hp - self.hp)
         self.one_shoot_kill = False
         self.buff_active = False
         self.buff_tick = 0
         self.buff_end = 0
         self.buff_interval = 0.5
         self.last_crazy_time = 0
         self.crazy_interval = 15
         self.waterflow_done = 0
         self.fight_finish = False
         self.max_white_hp = 500000
         self.white_hp = 500000
         self.white_hp_defend = 2000
         self.is_mistune_state = False
         self.is_mistune_state_end = time.time()
         self.defend_break = False
         self.interupt = False
         self.stun = False
         self.stun_end = time.time()
         self.defend_hp = 100000
         self.player_boost_dmg = 0.01
         self.defend_awal = self.defend
         self.player_boost_asli = self.player_boost_dmg
         self.is_buff_after_stun = False
         self.base_atk_awal = self.base_attack
         self.buff_after_stun_end = time.time()
         self.damage_ignore = 0
         self.damage_ignore_awal = 0
         self.negative_status_effect = False
         self.skill_1_count = 0
         self.skill_2_count = 0
         self.ultimate_count = 0
         self.negative_status_count = 0
         self.negative_status_max = 10
         self.ledakan_negative_status = False
         self.immune_end_time = time.time()
         self.cek_ledakan_kedua = False
         self.damage_diterima_immune = 0
         self.positive_status_effect = False
         self.positive_status_max = 10
         self.positive_status_count = 0
         self.boost_damage = 0.01
         self.boost_damage_asli = self.boost_damage
         self.cdm_awal = self.cdm
         self.cr_awal = self.cr
         self.skill_1cd_awal = self.skill_1cd
         self.skill_2cd_awal = self.skill_2cd
         self.ultimate_cd_awal = self.ultimate_cd
         self.waterflow_dance_cd = 15
         self.waterflow_dance_last = time.time()
         self.waterflow_dance_count = 0
         self.immune_status = False
         self.heal_count_1_percent = 0
         self.crit_pity = 0
     def show_header(self):
         print(f"=== {self.name}===")
         print(f"       <{self.title}>     ")
     def  crit_check(self):
         peluang_sekarang = (self.cr * 0.5) + self.crit_pity 
         if random.random() <= (peluang_sekarang/100):
             self.crit_pity = 0
             return True
         else:
             self.crit_pity += (self.cr * 0.5)
             return False
         
     def serang(self):
         if self.crit_check():
             damage = self.base_attack
             attack = int(damage *(self.cdm/100))
             print (f"CRITICAL HIT,{attack}")     
         else:
             attack = self.base_attack
             print(f"NO CRITICAL,{attack}")
             
         return attack
     def skill_1(self,kena_player = True):
             stun_duration = 1.2
             knockback_status= True
             tusukan1_2 = (self.base_attack*0.5)*2 #50
             time.sleep(0.3)
             tusukan3 = self.base_attack*2.0#200
             base_damage = tusukan1_2 + tusukan3
             total_damage = tusukan1_2 + tusukan3 +(self.boost_damage*base_damage)
             if self.crit_check():
                 total_damage *= (self.cdm/100)
             else:
                 total_damage *= 1.0
             
             self.skill_1_count += 1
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
              base_damage = pukulan_berat + bleed_estimasi
              total_damage2 = base_damage + (base_damage*self.boost_damage)
              if self.enrage_mode:
                  total_damage2 *=1.2   
              
              defend_up = 0
              if kena_player:
                  defend_up = self.defend*(self.base_attack*0.05)
                  self.defend += defend_up
              print(f"TOTAL DAMAGE: {total_damage2}")
              self.skill_2_count += 1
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
           
            
            
          
          base_damage = self.base_attack*self.cdm + (self.max_hp*0.05)
          ultimate_damage = base_damage + (base_damage*self.boost_damage)
          if self.enrage_mode :
              ultimate_damage *= 1.5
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
              
          self.ultimate_count += 1    
          self.last_ultimate_time = time.time()
              
          return ultimate_damage,stun_duration,kena_player,kill_dmg,poison_duration
    
     def buff (self):
      current_time = time.time()
      
      if self.hp <= (self.max_hp * 0.7) and not self.buff_active:
        self.buff_active = True
        self.buff_end = current_time + 5
        self.buff_tick = current_time + self.buff_interval
        return "BUFF STARTED"
        
      if self.buff_active:
        if current_time <= self.buff_end:
            if current_time >= self.buff_tick:
                self.base_attack += 40
                self.cr += 0.5
                self.defend += (self.defend * 0.005)
                self.hp -= (self.hp*0.025)
                self.buff_tick += self.buff_interval
                return f"BUFF ACTIVE " , f"BASE ATTACK : {self.base_attack} | CR : {self.cr},| DEFEND : {self.defend} | HP : {self.hp}"
                
            else:
                 self.buff_active = False
                 return "BUFF ENDED"
                 
      return "NO BUFF"
      
      
     def new_mode(self):
      if self.hp <= (self.max_hp*0.5) and not self.enrage_mode:
          self.enrage_mode = True
          self.base_attack = (self.base_attack *2)
          self.cr = (self.cr*0.25) + self.cr
          self.cdm += 1.0
          self.defend =(self.defend * 0.5 )+ self.defend
          self.skill_1cd -= 2
          self.skill_2cd -=3
          self.ultimate_cd -=3
          if self.hp >= (self.max_hp*0.2):
              self.base_attack = self.base_atk_awal
              self.cr = self.cr_awal
              self.cdm = self.cdm_awal
              self.skill_1cd = self.skill_1cd_awal
              self.skill_2cd = self.skill_2cd_awal
              self.ultimate_cd = self.ultimate_cd_awal    
          return True
      return False
      
      def waterflow_dance(self):
          original_attack = self.base_attack
          self.base_attack *= 2.5
          for hit in range (1, 5):
              self.serang()
              if hit % 2 == 0:
                      time.sleep(0.4)
 
          for hit in range (2):
             self.skill_1()
             if hit % 1 == 0:
                 time.sleep(0.4)
          self.base_attack = original_attack
          
             
     def crazy_1 (self):
        current_time = time.time()
        if current_time - self.last_crazy_time >= self.crazy_interval :
            self.last_crazy_time = current_time
            self.base_attack +=25
            self.defend += 20
            self.cr += random.uniform(0.05,0.15)
        if self.cr > 1.0 :
          over_cr = self.cr - 1.0
          self.cdm += over_cr
        return f"CRAZY MODE! ATK : {self.base_attack } | CR : {self.cr: .2f} | CDM : {self.cdm : .2f}"
        
     def tune_break(self):
            defend_break_dmg = 30000
            if self.defend_hp <= 0 and not self.defend_break :
               self.defend_break = True
               self.hp = max(0,self.hp - defend_break_dmg)
               self.interupt = True
               current_time = time.time()
               self.stun = True
               self.stun_end = current_time+ 1.5
               return f"TUNE BREAK {defend_break_dmg}"
               
            if self.stun and time.time() >= self.stun_end :
                   self.stun = False
                   self.interupt = False
                   self.defend_break = False
                   return " BOSS PULIH"
                   
            return None
            
            
     def mistune_state (self):
            if self.white_hp <= 0 and not self.is_mistune_state :
                self.is_mistune_state = True
                self.white_hp = 0 
                self.interupt = True
                self.stun = True 
                self.player_boost_dmg *= 1.5
                self.defend = False
                stun_duration = 5
                self.stun_end = time.time() + stun_duration 
            if self.is_mistune_state and time.time() >= self.stun_end :
                self.is_mistune_state = False
                self.player_boost_dmg = self.player_boost_asli
                self.stun = False
                self.interupt = False
                self.is_buff_after_stun = True
                self.base_attack = self.base_atk_awal*2
                self.defend = self.defend_awal*2
                buff_duration = 5
                self.buff_after_stun_end = time.time() + 5
                self.damage_ignore = 100000
                
                if self.buff_after_stun and time.time() >= self.buff_after_stun_end :
                    self.is_buff_after_stun = False
                    self.base_attack = self.base_atk_awal 
                    self.defend = self.defend_awal
                    self.damage_ignore = self.damage_ignore_awal
                    
     def negative_status (self):
                 if self.ultimate_count == 2 or self.skill_1_count == 2 and self.skill_2_count == 2 :
                     self.negative_status_effect = True
                     self.ultimate_count = 0
                     self.skill_1_count = 0
                     self.skill_2_count = 0
                     
                     if self.negative_status_effect and self.negative_status_count < self.negative_status_max :
                         self.negative_status_count += 1
                         self.negative_status_effect= False
                         self.base_attack += self.base_atk_awal * 0.05 
                         print (f"STACK BERTAMBAH : {self.negative_status_count} /10 ! ATTACK BOSS UP! ")
                         
                         if self.negative_status_count == 10 and self.negative_status_effect :
                             self.negative_status_effect = False
                             self.base_attack = self.base_atk_awal
                             self.negative_status_count = 0
                             self.ledakan_negative_status = True
                             if self.ledakan_negative_status :
                                 self.immune_end_time = time.time() + 2
                                 heal = self.max_hp *0.005
                                 self.hp = min(self.max_hp , self.hp + heal )
                                 bomb_damage = 7000
                                 become_ice = True
                                 print(f"STACK 10 ! BOSS IMMUNE 2 SECOND  AND HEAL {heal} .LEDAKAN {bomb_damage} ACTIVE")
                                 self.cek_ledakan_kedua = True
                                 self.damage_diterima_immune = 0
 
     def  positive_status (self):
             self.positive_status_effect = True
             if self.positive_status_effect and self.hp < 0.4 and self.positive_status_count > self.positive_status_max :
                 self.positive_status_effect = False
                 self.positive_status_count += 1
                 self.boost_damage = 0.1
                 print(f"POSITIVE STATUS ACTIVE  BOOST = {self.boost_damage} | STACK = {self.positive_status_count} ")
                 
                 if self.positive_status_count == 10 and self.positive_status_effect :
                     self.positive_status_effect = False
                     self.boost_damage = self.boost_damage_awal
                     self.positive_status_count = 0
                     for i in range(1,4):
                         self.serang()
                         if i %1 == 0:
                             time.sleep(0.4)
                     print(f"STACK = 10 BOSS SERANG 3 kali SERANGAN KE { i+1}")
                     
                     
     def last_dance(self):
                     if self.hp <= (self.max_hp*0.01) :
                         self.enrage_mode = True
                         self.skill_1()
                         time.sleep(0.5)
                         self.skill_2()
                         time.sleep(0.5)
                         self.cdm += 300
                         for i in range (3):
                             self.serang()
                             time.sleep(1)
                         self.waterflow_dance()
                         current_time = time.time()
                         self.immune_status = True
                         self.immune_end_time = time.time()
                 

    
                                 
                             
                         
                         
                         
                     
                     
                     
                     
                     
                     
             
             
             
             
                                                 
                                                 
                                                 
                                                 
                                                 
                                                 
                         
                 
            
                
            
             
             
             
             
             
            
            
            
             
     def update(self,elapsed_time,arena_time):
                   if self.fight_finish:
                       return
                       
                           
                               
                   if self.hp <= 0 or elapsed_time >= arena_time:
                       self.fight_finish = True
                       return
                    
                   self.tune_break()
                   self.mistune_state()
                   self.positive_status()
                   self.negative_status()
                   if self.cek_ledakan_kedua and time.time() >= self.immune_end_time :
                                     self.cek_ledakan_kedua = False
                                     target_damage  = self.hp* 0.05
                                     if self.damage_diterima_immune < target_damage :
                                         self.negative_status_count = 10
                                         bomb_damage =3000
                                         become_ice = True
                                         print(f"FAILED  DAMAGE ({self.damage_diterima_immune}) KURANG DARI {target_damage}. LEDAKAN KEDUA  {bomb_damage}!")
                                         self.negative_status_count = 0
                                         self.ledakan_negative_status = False
                                     else:
                                         self.ledakan_negative_status = False
                                         print("SUCCES!!, ledakan kedua batal ")
                   
                   if not self.stun:
                       self.serang()
                       self.skill_1()
                       self.skill_2()
                       self.ultimate()
                       
                       
                       if elapsed_time > (arena_time - 120):
                          crazy_msg = sentinel.crazy_1()
                          print(crazy_msg)
                       if elapsed_time >= arena_time:
                           if self.one_shoot_kill == False :
                               self.one_shoot_kill = True
                               self.base_attack = sentinel.max_hp
                               print( "TIME IS UP  YOU DIED")
             
         
                       status_buff = sentinel.buff()
                       if status_buff != "NO BUFF":
                           print(status_buff)
             
                       if self.new_mode():
                            print("BOSS ENTERED ENRAGE MODE")
                       if self.enrage_mode and self.hp <= (self.max_hp *0.2) :
                            self.enrage_mode = False
                            self.environtment_effect = True
                                     
                            self.defend *= 1.5
                            self.base_attack *= 1.5
                            self.hp += (sentinel.lost_hp*0.4)
                            start_time = time.time()
                            elapsed_time = time.time() - start_time
                            while elapsed_time > arena_time - 60:
                                if elapsed_time - self.waterflow_dance_last < self.waterflow_dance_cd :
                                    self.waterflow_dance()
                                    self.waterflow_dance += 1
                                    if self.waterflow_dance ==3 : 
                                        for i in range(1,3):
                                            self.waterflow_dance()
                                            if i %1 == 0:
                                                time.sleep(0.3)
                                                
class Bossphase2(Boss):
    def __init__(self):
        super().__init__()
        self.title = "Eclipse of the Fading Sanctum"
        self.base_attack = int(self.base_attack *1.5)
        self.cr = 65
        self.max_hp = int(self.max_hp *1.5)
        self.hp = self.max_hp
        self.cdm = 270
        self.defend = int(self.defend * 1.5)
    def serang(self,combo = False):
         damage = self.base_attack
         if self.hp >= (self.max_hp*0.7) or combo == True:
             if self.check_crit():
                 attack = int(damage * (self.cdm/100))
                 print(f"CRITICAL DAMAGE | DAMAGE : {attack}")
             else:
                 attack = damage
                 print(f"NO CRITICAL DAMAGE : {attack}")
             return attack
          
         elif self.hp >= (self.max_hp*0.5):
              attack_1 = self.serang(combo = True)
              time.sleep(0.5)
              persen_hilang = (self.max_hp  -self.hp) / self.max_hp
              attack_2 = int(damage* (1+ persen_hilang))
              print(f"DAMAGE UP !DAMAGE :{attack_2}")
              
              return attack_1 + attack_2
              
         else :
              attack_1 = self.serang(combo = True)
              time.sleep(0.4)
              attack_2 = int(damage* (self.cdm/100))
              time.sleep(0.4)
              persen_hilang = (self.max_hp - self.hp) / self.max_hp
              attack_3 = int (damage*(1.2+persen_hilang))
              
              return attack_1 + attack_2 + attack_3
            
          
                 
                 

                                                
                                                
                                            
                            
                   
                  
                       
                       
               
               
                
           
                
        
        
          
          
      
     
     
     
        
       
           
      
              
      
          
      
     
    
      
          
              
              
              
              
              
              
          
               
                     
                     
                  
                  
              
                 
              
                  
         
         
sentinel = Boss()
print(f"WORLD BOSS =, {sentinel.name}")
print(f"HP =,{sentinel.hp}",f" ATTACK =,{sentinel.base_attack}")


arena_time = 5*60
start_time = time.time()

while time.time() - start_time < arena_time:
         current_time = time.time()         
         elapsed_time = time.time() - start_time
         
         sentinel.update(elapsed_time,arena_time)
         
         if sentinel.fight_finish:
                 if elapsed_time >= arena_time :
                     print("===YOU LOSE===")
                     break
                     
                 if type(sentinel) is Boss :
                      print ("PHASE 2")
                      sentinel = Bossphase2()
                 elif type(sentinel) is Bossphase2 :
                      print ("PHASE 3")
                      sentinel = Bossphase3()
                 elif type(sentinel) is Bossphase3 :
                      print ("PHASE 4")
                      sentinel = Bossphase4()
                 elif type(sentinel) is Bossphase4:
                       print("===YOU WIN")
                       break
                 
         
          
         
         
         if current_time <= sentinel.bleed_end:
             if current_time >= sentinel.tick_bleed_tick:
                 print(f"BLEED TICK !,{sentinel.bleed_damage} HP")
                 sentinel.tick_bleed_tick += sentinel.bleed_interval
                 
         if sentinel.poison_peluang_active and current_time  <= sentinel.poison_end :
             if current_time >= sentinel.tick_poison_tick:
                 print(f"POISON TICK !,{sentinel.poison_damage}HP")
             
         if sentinel.immune_status :
              if current_time < sentinel.immune_end_time + 5:
                             sentinel.immune_status = True 
                             #player_damage  class player hasnt defined 
                             sentinel.damage_diterima_immune += 0 # will be changed  while class player has been created
              else:
                             if sentinel.damage_diterima_immune > (self.max_hp*0.05):
                                 sentinel.hp = 0
                             else:
                                 sentinel.hp += (self.max_hp *0.05)
                             sentinel.heal_count_1_percent += 1
                             sentinel.immune_status = False
                             if sentinel.heal_count_1_percent == 2 :
                                   if current_time < sentinel.immune_end_time + 7 :
                                       sentinel.immune_status = True 
                                       #player_damage hasnt defined
                                       sentinel.damage_diterima_immune += 0 #will changed
                                   else :
                                       if sentinel.damage_diterima_immune > (self.max_hp *0.045):
                                           sentinel.hp = 0
                                       else:
                                           sentinel.hp += (self.max_hp*0.06)
                                           log_damage = [serang()*2 for x in range (4)]
                                           
                                           for hit,dmg in enumerate(log_damage,start = 1):
                                               print(f"serangan ke -{hit} : {dmg}")
                                               if hit %1 ==0:
                                                   time.sleep(0.4)
                                       sentinel.immune_status = False
                                       sentinel.heal_count_1_percent += 1
                                       if sentinel.heal.count_1_percent >= 3 and current_time < sentinel.immune_end_time + 7:
                                           sentinel.immune_status = True
                                           log_damage = [skill_1*1.5 for x in range (3)]
                                           for hit,dmg in enumerate(log_damage,start = 1):
                                            print(f"skill_1 ke-{hit} :{dmg}")
                                           if hit %1 ==0 :
                                               time.sleep(0.5)
                                               if current_time > sentinel.immune_end_time +7 :
                                                   sentinel.immune_status = False
                                       
                                           
                                           
                                       
                                       
                                   
                                   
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
                  
             time.sleep(1.0)
             
             
            
         
         
 
      
     
     
