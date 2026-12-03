import unittest
from dataclasses import replace
from agente.motor import *
from evaluacion_agente import episodio
from agente.expectimax import planificar_expectimax
class Seguridad(unittest.TestCase):
    def test_letra_invalida(self):
        with self.assertRaises(ValueError): transicion(Estado(),acciones(Estado())[0],'Z')
    def test_letra_vacia(self):
        with self.assertRaises(ValueError): transicion(Estado(),acciones(Estado())[0],'')
    def test_nodo_invalido(self):
        with self.assertRaises(ValueError): transicion(Estado(),Accion('X','pregunta'),'A')
    def test_indice_invalido(self):
        with self.assertRaises(ValueError): transicion(Estado(),Accion(NODOS[0],'pregunta',99),'A')
    def test_tipo_invalido(self):
        with self.assertRaises(ValueError): transicion(Estado(),Accion(NODOS[0],'X'),'A')
    def test_presupuesto_cero(self):
        with self.assertRaises(ValueError): transicion(Estado(presupuesto=0),acciones(Estado())[0],'A')
    def test_meta_terminal(self):
        self.assertFalse(acciones(Estado(dominados=NODOS)))
    def test_profundidad_invalida(self):
        with self.assertRaises(ValueError): planificar_expectimax(Estado(),0)
    def test_repeticion(self):
        s=Estado(); a=acciones(s)[0]; s=transicion(s,a,'B')
        with self.assertRaises(ValueError): transicion(s,a,'B')
    def test_estados_independientes(self):
        s=Estado(); t=transicion(s,acciones(s)[0],'A'); self.assertEqual(s,Estado()); self.assertNotEqual(s,t)
    def test_error_persistente(self):
        s=Estado(rachas_error=(6,0,0,0,0,0)); self.assertFalse(acciones(s)); self.assertIn('sin_acciones',motivo_fin(s))
    def test_presupuesto_simulacion(self):
        for arch in ('fijo','reactivo','expectimax_1','expectimax'):
            r,_=episodio(0,arch,3); self.assertLessEqual(r['interacciones'],3)
