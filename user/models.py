from django.db import models
from django.contrib.auth.models import User
from PIL import Image


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE) #ondelete means that if the user is deleted, the profile will also be deleted

    image = models.ImageField(default='profile_pics/default.jpg', upload_to='profile_pics')

    def __str__(self):
        return f'{self.user.username} Profile' # this will return the username of the user and the word "Profile" when we print the profile object
    
    def save(self):
        super().save() # this will save the profile object to the database
        img = Image.open(self.image.path) # this will open the image that was uploaded
        if img.height > 300 or img.width > 300: # this will check if the image is larger than 300x300 pixels
            output_size =(300,300) # this will set the output size to 300x300 pixels
            img.thumbnail(output_size) # this will resize the image to the output size
            img.save(self.image.path) # this will save the resized image to the same path as the original image 
            