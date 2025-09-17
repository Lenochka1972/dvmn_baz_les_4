from PIL import Image

monro=Image.open('monro.jpg')
red, green, blue=monro.split()


crop=50 #на сколько уменьшаем ширину картинки
crop_half=crop*0.5

cropped1=(crop, 0, monro.width, monro.height) #координаты для обрезания слева
cropped2=(crop_half, 0, monro.width-crop_half, monro.height) #координаты для обрезания с двух сторон
cropped3=(0, 0, monro.width-crop, monro.height) #координаты для обрезания справа

red_cropped_1=red.crop(cropped1)
red_cropped_2=red.crop(cropped2)
red_blended=Image.blend(red_cropped_1, red_cropped_2, 0.5)


blue_cropped_1=blue.crop(cropped3)
blue_cropped_2=blue.crop(cropped2)
blue_blended=Image.blend(blue_cropped_1, blue_cropped_2, 0.5)

green_cropped=green.crop(cropped2)

new_monro=Image.merge('RGB', (red_blended, green_cropped, blue_blended))
new_monro.save('mew_monro.jpg')

new_monro.thumbnail((80, 80))
new_monro.save('mew_monro_little.jpg')

