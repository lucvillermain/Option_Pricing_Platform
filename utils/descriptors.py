# PositiveFloat is a simple descriptor which performs
# both value checking (positive )and type checking (float)
# PositiveFloat has 3 methods, __set_name__ , __get__ and __set__ 
# to control how an attribute is accessed, set and deleted 

class PositiveFloat:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Value must be numeric")
        if value <= 0:
            raise ValueError("Value must be positive")
        setattr(instance, self.private_name, float(value))
