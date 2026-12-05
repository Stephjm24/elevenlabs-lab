#!/bin/bash
# $1 in, $2 out : remove the "CUH" subtitle line from the 3 s title card and redraw it without the name
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
A="if(lt(t,0.1),0,if(lt(t,0.6),(t-0.1)/0.5,if(lt(t,2.5),1,if(lt(t,3.0),(3.0-t)/0.5,0))))"
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]delogo=x=515:y=528:w=890:h=62:enable='lt(t,3.05)',drawtext=fontfile=$FONT:text='An imagined day in a nursing service':fontsize=40:fontcolor=0xBED7EB:x=(w-text_w)/2:y=560-ascent/2-6:alpha='$A':enable='lt(t,3.05)'[v]" -map "[v]" -map 0:a -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -r 25 -c:a aac -b:a 160k -ar 44100 -ac 2 "$2"
