#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 13:19:42 2026

@author: victor
"""

class Animal:
    def __init__(self, name):
        self.name = name
        
    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} barks"

class Cat(Animal):
    def speak(self):
        return f"{self.name} meows"

def make_sound(animal: Animal):
    print(animal.speak())

dog = Dog("Bob")
cat = Cat("Tom")
animals = [dog, cat]

for animal in animals:
    make_sound(animal)