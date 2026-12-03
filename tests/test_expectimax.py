import unittest
from agente.motor import Estado, acciones, transicion
from agente.expectimax import probabilidades, planificar_expectimax
class ExpectimaxTests(unittest.TestCase):
    def test_probabilidades(self):
        s=Estado(); a=acciones(s)[0]; p=probabilidades(s,a)
        self.assertAlmostEqual(sum(p.values()),1); self.assertTrue(all(0<v<1 for v in p.values()))
    def test_accion_valida(self):
        from agente.motor import Accion
        s=Estado(); d=planificar_expectimax(s,2); self.assertIn(Accion(**d['plan']['accion']),acciones(s))
        self.assertEqual(set(d['plan']['ramas']),set('ABCD'))
    def test_reproducible(self):
        self.assertEqual(planificar_expectimax(Estado(),1),planificar_expectimax(Estado(),1))
    def test_terminal(self):
        self.assertNotIn('accion',planificar_expectimax(Estado(presupuesto=0))['plan'])
    def test_profundidad(self):
        with self.assertRaises(ValueError): planificar_expectimax(Estado(),0)
    def test_utilidad(self):
        from agente.motor import heuristica, Accion
        s=Estado(); d=planificar_expectimax(s,1); a=Accion(**d['plan']['accion']); p=probabilidades(s,a)
        self.assertAlmostEqual(d['utilidad_esperada'],sum(p[r]*heuristica(transicion(s,a,r)) for r in p))
