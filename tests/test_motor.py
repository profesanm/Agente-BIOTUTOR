import unittest
from agente.motor import *
from agente.conocimiento import BANCO

def correcta(a):
    return next(o['letra'] for o in BANCO[a.nodo][a.indice]['opciones'] if o['es_correcta'])
def error(a):
    return next(o['letra'] for o in BANCO[a.nodo][a.indice]['opciones'] if not o['es_correcta'])
class MotorTests(unittest.TestCase):
    def test_banco(self):
        self.assertEqual(sum(map(len,BANCO.values())),60)
        self.assertEqual(len({q['id'] for qs in BANCO.values() for q in qs}),60)
        for qs in BANCO.values():
            for q in qs: self.assertEqual(sum(o['es_correcta'] for o in q['opciones']),1)
    def test_ramas(self):
        p=planificar(Estado()); self.assertEqual(set(p['plan']['ramas']),set('ABCD')); self.assertGreater(p['nodos_explorados'],4)
    def test_inmutable(self):
        s=Estado(); planificar(s); self.assertEqual(s,Estado())
    def test_presupuesto(self): self.assertFalse(acciones(Estado(presupuesto=0)))
    def test_prerrequisito(self): self.assertEqual({a.nodo for a in acciones(Estado())},{NODOS[0]})
    def test_invalida(self):
        with self.assertRaises(ValueError): transicion(Estado(),Accion(NODOS[1],'pregunta'),'A')
    def test_primer_acierto(self):
        s=Estado(); a=acciones(s)[0]; s=transicion(s,a,correcta(a)); self.assertIn(a.nodo,s.dominados); self.assertEqual(acciones(s)[0].nodo,NODOS[1])
    def test_reevaluacion(self):
        s=Estado(); a=acciones(s)[0]; s=transicion(s,a,error(a)); b=acciones(s)[0]; self.assertNotEqual(a.indice,b.indice); self.assertIn(b.tipo,('pista','refuerzo')); s=transicion(s,b,correcta(b)); self.assertFalse(s.dominados); c=acciones(s)[0]; self.assertEqual(c.tipo,'pregunta'); self.assertNotEqual(c.indice,b.indice); s=transicion(s,c,correcta(c)); self.assertIn(a.nodo,s.dominados); self.assertFalse(s.errores)
    def test_reproducible(self): self.assertEqual(planificar(Estado()),planificar(Estado()))
    def test_agotamiento(self):
        s=Estado()
        for i in range(6):
            a=acciones(s)[0]; self.assertNotIn(BANCO[a.nodo][a.indice]['id'],s.usadas); s=transicion(s,a,error(a))
        self.assertFalse(acciones(s)); self.assertFalse(meta(s))
    def test_ruta_alternativa(self):
        s=Estado(); a=acciones(s)[0]; s=transicion(s,a,correcta(a))
        for i in range(6):
            a=next(a for a in acciones(s) if a.nodo==NODOS[1])
            if i>=3: self.assertIn(a.tipo,('ejemplo','refuerzo','pregunta'))
            s=transicion(s,a,error(a))
        self.assertNotIn(NODOS[1],s.dominados)
        self.assertEqual({a.nodo for a in acciones(s)},{NODOS[4]})
    def test_errores_no_borrados(self):
        s=Estado(); a=acciones(s)[0]; s=transicion(s,a,error(a))
        self.assertTrue(s.pendientes)
        self.assertFalse(s.dominados)
    def test_puntaje_intentos(self):
        self.assertEqual([puntaje_intento(n) for n in range(6)],[0,100,70,40,15,15])
        s=Estado(); a=acciones(s)[0]; s=transicion(s,a,error(a)); b=acciones(s)[0]; s=transicion(s,b,correcta(b)); self.assertEqual(s.puntaje,0); c=acciones(s)[0]; s=transicion(s,c,correcta(c)); self.assertEqual(s.puntaje,40)
    def test_meta(self):
        s=Estado()
        for _ in NODOS:
            a=Accion(**planificar(s)['plan']['accion']); s=transicion(s,a,correcta(a))
        self.assertTrue(meta(s)); self.assertFalse(acciones(s))
