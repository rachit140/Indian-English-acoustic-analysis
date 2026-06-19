# Batch Duration + COG Extractor (Updated)
# -----------------------------------------
# Works on the cleaned folders output by rename_and_convert.py
# All files are now .wav so this will work cleanly.
#
# Run this script 4 times in Praat:
#   1. folder = thanks_pre_clean,  output = thanks_pre_results.csv
#   2. folder = thanks_post_clean, output = thanks_post_results.csv
#   3. folder = there_pre_clean,   output = there_pre_results.csv
#   4. folder = there_post_clean,  output = there_post_results.csv
#
# HOW TO RUN:
#   Praat menu -> New Praat script -> paste this -> Ctrl+R / Cmd+R

form Batch Duration and COG Extraction
    sentence folder C:\path\to\thanks_pre_clean
    sentence output_csv thanks_pre_results.csv
    real timing_start 0.0
    real timing_end 0.12
endform

Create Strings as file list: "fileList", folder$ + "\*.wav"
numFiles = Get number of strings

if numFiles = 0
    # Try forward slash in case on Mac/Linux
    removeObject: "Strings fileList"
    Create Strings as file list: "fileList", folder$ + "/*.wav"
    numFiles = Get number of strings
endif

if numFiles = 0
    exitScript: "No .wav files found in: " + folder$
endif

writeFileLine: output_csv$, "filename,duration_ms,cog_hz"

for i from 1 to numFiles
    selectObject: "Strings fileList"
    filename$ = Get string: i

    # Try both slash types for cross-platform
    filepath$ = folder$ + "\" + filename$

    Read from file: filepath$
    soundID = selected("Sound")
    name$ = selected$("Sound")
    total_dur = Get total duration

    # Clamp timing window
    t_start = timing_start
    t_end = timing_end
    if t_end > total_dur
        t_end = total_dur
    endif
    if t_start >= t_end
        t_start = 0
        t_end = total_dur / 3
    endif

    # Extract the fricative segment
    selectObject: soundID
    Extract part: t_start, t_end, "rectangular", 1, "no"
    segmentID = selected("Sound")

    dur_ms = (t_end - t_start) * 1000

    # Get Centre of Gravity from spectrum
    To Spectrum: "yes"
    spectrumID = selected("Spectrum")
    cog = Get centre of gravity: 2

    appendFileLine: output_csv$, name$, ",", fixed$(dur_ms, 2), ",", fixed$(cog, 2)

    removeObject: spectrumID
    removeObject: segmentID
    removeObject: soundID
endfor

removeObject: "Strings fileList"

writeInfoLine: "Done! Processed " + string$(numFiles) + " files." + newline$ + "Results: " + output_csv$
