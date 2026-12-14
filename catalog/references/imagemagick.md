# ImageMagick

First decide on the pixel dimensions, color space, and transparency. After cropping, use `+repage` to reset the virtual canvas offset if you want the cropped image to be the new canvas. Keep the offset if you need to align the image to its original coordinates. Arrange the inputs in the order they should appear, using `+append` to join them horizontally and `-append` to join them vertically. For alpha compositing, you must check the order of the foreground and background in the image list.

ImageMagick 7 is usually invoked with `magick`. Version 6.x uses different entry points for its subcommands. You can use identify to list the width, height, page offset, channels, and color space. For a stitch that must preserve pixel values, you should also compare corresponding regions before and after joining. Save the commands and the inputs for each layer so you can revise the post-processing.

[Official documentation](https://imagemagick.org/script/command-line-processing.php)
