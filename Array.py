####### License Information ########################################################
# This program is free software: you can redistribute it and/or modify it under the
#  terms of the GNU General Public License as published by the Free Software 
#  Foundation, either version 3 of the License, or (at your option) any later
#  version.
#
# This program is distributed in the hope that it will be useful, but WITHOUT ANY
#  WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
#  PARTICULAR PURPOSE. See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along with 
# this program. If not, see <https://www.gnu.org/licenses/>.
#
#####################################################################################    


######## File Information ###########################################################
# Assignment: CPSC 335 - Project 2
# Filename: part_a.py
# Author: Cameron Abo
# CWID: 824933428
# Date: 2023-10-01
#####################################################################################

class Array:
    """ Class representing a simple array structure."""
    def __init__(self):
        self.capacity = 10  # Initial capacity
        self.data = [None] * self.capacity  # Pre-allocate with capacity
        self.n = 0

    def append(self, value):
        """ Append value to the end of the array."""
        if self.n >= self.capacity:
            print("Array is at max capacity, element was not added.")
        else:
            self.data[self.n] = value
            self.n += 1

    def insert_at(self, index, value):
        """ Insert value at specified index in the array."""
        if self.n >= self.capacity:
            print("Array is at max capacity, element was not added.")
        else:
            for i in range(self.n, index, -1):
                self.data[i] = self.data[i - 1]

            self.data[index] = value
            self.n += 1

    def delete_at(self, index):
        """ Delete element at specified index in the array."""
        if index < 0 or index >= self.n:
            print("Index out of bounds, no element was deleted.")
        else:
            for i in range(index, self.n - 1):
                self.data[i] = self.data[i + 1]

            self.n -= 1

    def find(self, value):
        """ Find the index of the first occurrence of value in the array."""
        for i in range(self.n):
            if self.data[i] == value:
                return i
        return -1

    def __length__(self):
        """ Return the current size of the array."""
        return self.n

    def __str__(self):
        """ Print the contents of the array."""
        result = []
        for i in range(self.n):
            result.append(str(self.data[i]))
        return "[" + ", ".join(result) + "]"
    
    def is_empty(self):
        """ Check if the array is empty."""
        return self.n == 0
    
    def clear(self):
        """ Clear the array."""
        self.n = 0
        self.data = [None] * self.capacity

    
