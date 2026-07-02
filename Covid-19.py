import turtle

t = turtle.Turtle()

def DrawSpikeBody(BodyLenght):
  t.pd()
  t.rt(90)
  NewLenght = (BodyLenght * 1.2)
  t.fd(NewLenght)
  t.rt(90)
  
def DrawSpike(SpikeLenght):
  t.pd()
  DrawSpikeBody(SpikeLenght)
  DrawProteinTip(SpikeLenght)
  t.rt(90)
  NewSpinkLenght = (1.2 * SpikeLenght)
  t.fd(NewSpinkLenght)
  t.rt(90)
  
def DrawBody(Radius,SpikeAmount):
  RoundAngle = 360/SpikeAmount
  TurnAngle = (360.0/SpikeAmount)/RoundAngle
  distance1 = ((Radius*6.28318)/360.0)
  for y in range(RoundAngle):
    t.fd(distance1)
    t.lt(TurnAngle)
    
def DrawProteinTip(Lenght):
  dl = ( Lenght / 2 )
  t.fd(dl)
  for z in range(2):
    t.lt(120)
    t.fd(dl)
    t.fd(dl)
  t.lt(120)
  t.fd(dl)

def DrawVirus(SpikeAmount, TriangleRadius):
    for x in range(SpikeAmount):
        DrawBody(TriangleRadius, SpikeAmount)
        ScaledTriangle = ((TriangleRadius * 20) / 100)  
        DrawSpike(ScaledTriangle) 

t.clear()
t.speed(10)


DrawVirus(127,120)
