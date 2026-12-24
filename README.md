# Argentine League 2027 Prediction
Trying to predict the results of Argentine football's 2027 season using only hardware rng. 

You can verify that the predictions were not tampered with by checking the original SHA256SUMS file over at this [catbox](https://files.catbox.moe/8bt7n1) link. If you compare both files, they should reference each other and have different information on the file's timestamps.

The predictions were made using data from my laptop's hwrng interface. Beforehand, I checked if my laptop's RNG generator passed [Dieharder's tests](#dieharder-results) and it did. 

The predictions were made using a private divination program. This project's objective is determining if raw hardware RNG can be used as an interface in order to communicate with something external to our conscious mind (be it the unconscious, gods, the computer being alive, etc.) and with the capability of predicting the future. 
In order to simplify the communication method as much as possible, football results were chosen due to their unpredictable nature and each result was taken in as a simple yes/no answer, like a lie detector.

## How the Predictions Work
I will explain the output of each prediction and how it was used to determine what result to input into the prediction visualizer. 

The ```--fortune``` command creates a randomized string of text with a very basic phrase-structure template derived from many dictionaries to make the created phrases less chaotic, the structure of the phrase repeats but there are so many words it's near impossible to get a duplicate output. It also rolls a 1d3 dice and it picks an 8-ball style phrase like ```Fortune Outlook (Neutral): Beautiful Transformation!```; That segment is used to determine how to count the result.
The text created by ```--fortune``` was not used to determine what result to add into the match, just the Fortune Outlook's Good/Bad/Neutral result. It provides extra context for future revisions of what got divined. The input given to the ```--fortune``` command doesn't alter the output, it's only checked to verify what arguments were used in order to invoke the divination program.

In order to determine how many goals were scored in a match, the following steps were taken. It's impossible for the goal count to be accurate:

1. Zero-based numbering method in order to compensate the ```--roll```'s function lacking 0. (so, if the --roll lands on 1, it equals 0).
2. If a match is won or lost, the resulting number will be treated as a simple result (1-0, 2-0, 3-0). If they tie, the resulting number will be used to determine the tie (0-0, 1-1, 2-2).
3. The maximum goals allowed are limited to 3 for each team per match, in order to better approximate reality, as the expected goals per match for the Argentine league are around: 1,91 to 2,21 goals per match. 

For example: 
```text
!psi --fortune --iching --roll 1d4 newells vs barracas
LunaΨ answers:

LunaΨ divines: No one feigned shockingly.
Fortune Outlook (Neutral): Final Revelation!

LunaΨ casts: 23 ䷖ Bō • Splitting Apart [CL: 1, 2, 3. PL: 2] ⮕ 26 ䷙ Dà Chù • Supreme Cultivation

PL: One side of the bed has splintered apart. Attempts to further your endeavor will be futile: ominous to proceed.

PL Transformed: An axle from the carriage is broken.

LunaΨ rolls: 4
```
Means that Newells and Barracas Central reached a tie of 3-3. The 4 roll gets reduced to 3 due to zero-based numbering and the Fortune Outlook is Neutral (a tie). After getting the result, I added it into the visualizer. In order for the visualizer to work you need to have the template markdown files on the same directory as the ```resultados.json```, ```index.html``` and ```servidor.py``` files. Run the visualizer by executing the Python file with ```python3 servidor.py```. 


Keep in mind the visualizer is not an exact recreation of how the Argentine league works, things like team relegation are not 100% accurate, it works as a visual aid in order to see how each team performed on each date and to get some basic statistics going based on the original data.

I also included I Ching results for each match, as it can provide extra context as to what will happen on each match. This information was not used for figuring out the results, it's something that can be used to look back into once the games happen. 

The I Ching command works by using a completely even method for divining the trigrams and then hexagrams. Unlike the yarrow or coin methods, this one has completely even odds, as I have the theory that the I Ching works best when it uses the odds closest to even on the method used to divine, more with how the Daoists view the universe, one doesn't need to alter the odds to push a narrative or supposedly reflect reality, the universe/Dao is perfect as it is and it will show it's will when it flows without restriction (Yarrow stalk odds are biased by the ancients to transform the hexagrams into having too many yin lines on purpose, in order to supposedly emulate how the Dao gets perceived on reality by us, instead of letting reality be.)

## Checking The Predictions

In order to verify the predictions, install ```sha256sum```, a program that calculates and verifies SHA-256 (256-bit) cryptographic checksums (it create a fingerprint unique to a file). Once installed, move the ```resultados.json``` and ```session_2026-12-22_001.html``` into the same directory as SHA256SUMS and run ```sha256sum -c SHA256SUMS --ignore-missing"```. You should get a message saying that the sums are the same, alongside an error due to the extra text I added. Another way is to run ```sha256sum FILENAMEHERE``` on either ```resultados.json``` or ```session_2026-12-22_001.html``` and seeing that the number spit out is the same one that is inside SHA256SUMS.

## Dieharder Results
The CPU used for this project is a Ryzen 5 3500U. 
```text
#=============================================================================#
#            dieharder version 3.31.1 Copyright 2003 Robert G. Brown          #
#=============================================================================#
   rng_name    |rands/second|   Seed   |
stdin_input_raw|  1.11e+06  |4038748132|
#=============================================================================#
        test_name   |ntup| tsamples |psamples|  p-value |Assessment
#=============================================================================#
   diehard_birthdays|   0|       100|     100|0.64623076|  PASSED  
      diehard_operm5|   0|   1000000|     100|0.95179115|  PASSED  
  diehard_rank_32x32|   0|     40000|     100|0.28373592|  PASSED  
    diehard_rank_6x8|   0|    100000|     100|0.59714098|  PASSED  
   diehard_bitstream|   0|   2097152|     100|0.38010000|  PASSED  
        diehard_opso|   0|   2097152|     100|0.97632399|  PASSED  
        diehard_oqso|   0|   2097152|     100|0.61574696|  PASSED  
         diehard_dna|   0|   2097152|     100|0.11405398|  PASSED  
diehard_count_1s_str|   0|    256000|     100|0.96431096|  PASSED  
diehard_count_1s_byt|   0|    256000|     100|0.92889462|  PASSED  
 diehard_parking_lot|   0|     12000|     100|0.03697508|  PASSED  
    diehard_2dsphere|   2|      8000|     100|0.98110397|  PASSED  
    diehard_3dsphere|   3|      4000|     100|0.66738837|  PASSED  
     diehard_squeeze|   0|    100000|     100|0.45865684|  PASSED  
        diehard_sums|   0|       100|     100|0.27656348|  PASSED  
        diehard_runs|   0|    100000|     100|0.53169083|  PASSED  
        diehard_runs|   0|    100000|     100|0.15531881|  PASSED  
       diehard_craps|   0|    200000|     100|0.60346025|  PASSED  
       diehard_craps|   0|    200000|     100|0.76892084|  PASSED  
 marsaglia_tsang_gcd|   0|  10000000|     100|0.66393207|  PASSED  
 marsaglia_tsang_gcd|   0|  10000000|     100|0.34648197|  PASSED  
         sts_monobit|   1|    100000|     100|0.98415171|  PASSED  
            sts_runs|   2|    100000|     100|0.77637569|  PASSED  
          sts_serial|   1|    100000|     100|0.47435200|  PASSED  
          sts_serial|   2|    100000|     100|0.46725263|  PASSED  
          sts_serial|   3|    100000|     100|0.99062862|  PASSED  
          sts_serial|   3|    100000|     100|0.94051056|  PASSED  
          sts_serial|   4|    100000|     100|0.53831062|  PASSED  
          sts_serial|   4|    100000|     100|0.72025876|  PASSED  
          sts_serial|   5|    100000|     100|0.58169614|  PASSED  
          sts_serial|   5|    100000|     100|0.13815339|  PASSED  
          sts_serial|   6|    100000|     100|0.92474029|  PASSED  
          sts_serial|   6|    100000|     100|0.53557211|  PASSED  
          sts_serial|   7|    100000|     100|0.49117795|  PASSED  
          sts_serial|   7|    100000|     100|0.06727913|  PASSED  
          sts_serial|   8|    100000|     100|0.94954361|  PASSED  
          sts_serial|   8|    100000|     100|0.13695447|  PASSED  
          sts_serial|   9|    100000|     100|0.99997505|   WEAK   
          sts_serial|   9|    100000|     100|0.88041874|  PASSED  
          sts_serial|  10|    100000|     100|0.95310257|  PASSED  
          sts_serial|  10|    100000|     100|0.99771624|   WEAK   
          sts_serial|  11|    100000|     100|0.99378311|  PASSED  
          sts_serial|  11|    100000|     100|0.65831682|  PASSED  
          sts_serial|  12|    100000|     100|0.98828952|  PASSED  
          sts_serial|  12|    100000|     100|0.89119430|  PASSED  
          sts_serial|  13|    100000|     100|0.19972612|  PASSED  
          sts_serial|  13|    100000|     100|0.06017944|  PASSED  
          sts_serial|  14|    100000|     100|0.82867089|  PASSED  
          sts_serial|  14|    100000|     100|0.73287026|  PASSED  
          sts_serial|  15|    100000|     100|0.55007000|  PASSED  
          sts_serial|  15|    100000|     100|0.84092378|  PASSED  
          sts_serial|  16|    100000|     100|0.87828429|  PASSED  
          sts_serial|  16|    100000|     100|0.22080475|  PASSED  
         rgb_bitdist|   1|    100000|     100|0.67151693|  PASSED  
         rgb_bitdist|   2|    100000|     100|0.75802900|  PASSED  
         rgb_bitdist|   3|    100000|     100|0.30898504|  PASSED  
         rgb_bitdist|   4|    100000|     100|0.64816183|  PASSED  
         rgb_bitdist|   5|    100000|     100|0.63886233|  PASSED  
         rgb_bitdist|   6|    100000|     100|0.23301961|  PASSED  
         rgb_bitdist|   7|    100000|     100|0.73883023|  PASSED  
         rgb_bitdist|   8|    100000|     100|0.82914104|  PASSED  
         rgb_bitdist|   9|    100000|     100|0.14615028|  PASSED  
         rgb_bitdist|  10|    100000|     100|0.52206780|  PASSED  
         rgb_bitdist|  11|    100000|     100|0.21183888|  PASSED  
         rgb_bitdist|  12|    100000|     100|0.50332263|  PASSED  
rgb_minimum_distance|   2|     10000|    1000|0.80461957|  PASSED  
rgb_minimum_distance|   3|     10000|    1000|0.18692303|  PASSED  
rgb_minimum_distance|   4|     10000|    1000|0.19195658|  PASSED  
rgb_minimum_distance|   5|     10000|    1000|0.41572052|  PASSED  
    rgb_permutations|   2|    100000|     100|0.44670936|  PASSED  
    rgb_permutations|   3|    100000|     100|0.51622532|  PASSED  
    rgb_permutations|   4|    100000|     100|0.99417429|  PASSED  
    rgb_permutations|   5|    100000|     100|0.50095857|  PASSED  
      rgb_lagged_sum|   0|   1000000|     100|0.61314803|  PASSED  
      rgb_lagged_sum|   1|   1000000|     100|0.28449908|  PASSED  
      rgb_lagged_sum|   2|   1000000|     100|0.61312413|  PASSED  
      rgb_lagged_sum|   3|   1000000|     100|0.87264156|  PASSED  
      rgb_lagged_sum|   4|   1000000|     100|0.99475868|  PASSED  
      rgb_lagged_sum|   5|   1000000|     100|0.06605851|  PASSED  
      rgb_lagged_sum|   6|   1000000|     100|0.06270685|  PASSED  
      rgb_lagged_sum|   7|   1000000|     100|0.32878741|  PASSED  
      rgb_lagged_sum|   8|   1000000|     100|0.70628186|  PASSED  
      rgb_lagged_sum|   9|   1000000|     100|0.96397079|  PASSED  
      rgb_lagged_sum|  10|   1000000|     100|0.80391878|  PASSED  
      rgb_lagged_sum|  11|   1000000|     100|0.58121415|  PASSED  
      rgb_lagged_sum|  12|   1000000|     100|0.43148735|  PASSED  
      rgb_lagged_sum|  13|   1000000|     100|0.08299495|  PASSED  
      rgb_lagged_sum|  14|   1000000|     100|0.70971163|  PASSED  
      rgb_lagged_sum|  15|   1000000|     100|0.78128572|  PASSED  
      rgb_lagged_sum|  16|   1000000|     100|0.19302449|  PASSED  
      rgb_lagged_sum|  17|   1000000|     100|0.08876609|  PASSED  
      rgb_lagged_sum|  18|   1000000|     100|0.91721342|  PASSED  
      rgb_lagged_sum|  19|   1000000|     100|0.68933273|  PASSED  
      rgb_lagged_sum|  20|   1000000|     100|0.78248146|  PASSED  
      rgb_lagged_sum|  21|   1000000|     100|0.84386655|  PASSED  
      rgb_lagged_sum|  22|   1000000|     100|0.53460908|  PASSED  
      rgb_lagged_sum|  23|   1000000|     100|0.14840915|  PASSED  
      rgb_lagged_sum|  24|   1000000|     100|0.42592881|  PASSED  
      rgb_lagged_sum|  25|   1000000|     100|0.44998572|  PASSED  
      rgb_lagged_sum|  26|   1000000|     100|0.66447979|  PASSED  
      rgb_lagged_sum|  27|   1000000|     100|0.24878368|  PASSED  
      rgb_lagged_sum|  28|   1000000|     100|0.92692017|  PASSED  
      rgb_lagged_sum|  29|   1000000|     100|0.37318967|  PASSED  
      rgb_lagged_sum|  30|   1000000|     100|0.90390302|  PASSED  
      rgb_lagged_sum|  31|   1000000|     100|0.66171811|  PASSED  
      rgb_lagged_sum|  32|   1000000|     100|0.00532002|  PASSED  
     rgb_kstest_test|   0|     10000|    1000|0.38420138|  PASSED  
     dab_bytedistrib|   0|  51200000|       1|0.90964923|  PASSED  
             dab_dct| 256|     50000|       1|0.74547135|  PASSED  
Preparing to run test 207.  ntuple = 0
        dab_filltree|  32|  15000000|       1|0.37058391|  PASSED  
        dab_filltree|  32|  15000000|       1|0.80171351|  PASSED  
Preparing to run test 208.  ntuple = 0
       dab_filltree2|   0|   5000000|       1|0.05535850|  PASSED  
       dab_filltree2|   1|   5000000|       1|0.36173763|  PASSED  
Preparing to run test 209.  ntuple = 0
        dab_monobit2|  12|  65000000|       1|0.69529294|  PASSED  
```
