"""Sahand's portrait, drawn from photos: swept-up quiff over faded sides, dark rectangular glasses, a full moustache
and chin beard, an oversized sage tee. Lit from one side: a warm street lamp against the blue of the night.
Local space 600 x 720, face centred on x=300."""

FACE = ("M156 296C153 336 157 388 168 430C180 478 206 518 242 543C262 557 282 563 300 563C318 563 338 557 358 543"
        "C394 518 420 478 432 430C443 388 447 336 444 296C446 236 420 184 300 180C180 184 154 236 156 296Z")
HAIR = ("M168 270C154 240 145 206 150 172C155 138 178 112 206 97C224 87 240 76 254 58C258 70 257 80 252 89C280 77 308 63 334 40C338 53 335 65 328 76"
        "C356 68 388 61 418 43C420 58 414 71 404 81C430 82 456 88 480 100C477 112 469 120 459 124C474 156 474 204 441 270C437 250 429 236 414 226"
        "C400 217 386 214 372 214C362 207 340 210 326 206C310 212 300 205 284 209C268 206 252 214 238 213C226 220 214 218 204 226C188 236 176 250 168 270Z")
LOCKS = (("M178 252C170 200 186 132 254 58C258 92 240 128 233 166C228 192 228 206 236 214C212 220 192 232 178 252Z", "#2B2350", "#6F67B8"),
         ("M236 214C224 166 252 104 334 40C338 78 302 118 293 160C288 184 290 198 300 208C276 207 254 209 236 214Z", "#251D42", "#7A70C2"),
         ("M300 208C290 160 324 98 418 43C416 84 372 116 362 160C358 186 362 202 374 214C350 208 322 206 300 208Z", "#43293A", "#E79A72"),
         ("M374 214C366 168 398 120 480 100C466 136 438 148 429 184C426 206 429 224 437 246C424 226 402 216 374 214Z", "#5C3640", "#FFC08C"))
LENS_L = "M186 322C186 316 190 313 197 313L276 316C284 317 288 321 287 329L282 366C280 379 272 385 260 385L214 384C200 383 192 376 190 363Z"
LENS_R = "M414 322C414 316 410 313 403 313L324 316C316 317 312 321 313 329L318 366C320 379 328 385 340 385L386 384C400 383 408 376 410 363Z"
MOUST = ("M300 441C290 434 274 433 260 440C242 448 230 462 226 482C224 490 222 496 218 502C232 500 246 490 260 480C274 472 288 470 300 472"
         "C312 470 326 472 340 480C354 490 368 500 382 502C378 496 376 490 374 482C370 462 358 448 340 440C326 433 310 434 300 441Z")
CHIN = ("M218 500C214 524 224 546 246 560C264 573 284 579 300 579C316 579 336 573 354 560C376 546 386 524 382 500C374 508 362 513 350 514"
        "C340 509 326 511 318 516C310 512 290 512 282 516C274 511 260 509 250 514C238 513 226 508 218 500Z")
TEE = ("M-70 760C-66 700 -30 664 40 644C104 626 170 612 214 592C240 622 268 634 300 634C332 634 360 622 386 592C430 612 496 626 560 644C630 664 666 700 670 760Z")


def defs(u="p"):
    return f'''<linearGradient id="{u}skin" x1="150" y1="0" x2="450" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#5B3A63"/><stop offset=".42" stop-color="#8C5368"/><stop offset=".56" stop-color="#C97F66"/><stop offset=".8" stop-color="#EDA97E"/><stop offset="1" stop-color="#F6BC8C"/></linearGradient>
<linearGradient id="{u}lit" x1="260" y1="0" x2="450" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F0AE82"/><stop offset="1" stop-color="#FFD0A0"/></linearGradient>
<linearGradient id="{u}neck" x1="200" y1="0" x2="400" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#3B2749"/><stop offset=".6" stop-color="#6E4058"/><stop offset="1" stop-color="#C47B60"/></linearGradient>
<linearGradient id="{u}tee" x1="-60" y1="0" x2="660" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#1D2C3E"/><stop offset=".45" stop-color="#2D4648"/><stop offset=".72" stop-color="#4F6F5E"/><stop offset="1" stop-color="#86A07C"/></linearGradient>
<linearGradient id="{u}hair" x1="140" y1="60" x2="470" y2="250" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#15112C"/><stop offset=".55" stop-color="#1F1833"/><stop offset="1" stop-color="#3A2230"/></linearGradient>
<linearGradient id="{u}fL" x1="0" y1="236" x2="0" y2="352" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#15112C" stop-opacity=".95"/><stop offset=".5" stop-color="#15112C" stop-opacity=".6"/><stop offset="1" stop-color="#15112C" stop-opacity="0"/></linearGradient>
<linearGradient id="{u}sL" x1="0" y1="340" x2="0" y2="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#140D26" stop-opacity="0"/><stop offset=".45" stop-color="#140D26" stop-opacity=".34"/><stop offset="1" stop-color="#140D26" stop-opacity=".72"/></linearGradient>
<linearGradient id="{u}sR" x1="0" y1="340" x2="0" y2="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#5A2C33" stop-opacity="0"/><stop offset=".45" stop-color="#5A2C33" stop-opacity=".22"/><stop offset="1" stop-color="#5A2C33" stop-opacity=".62"/></linearGradient>
<linearGradient id="{u}iris" x1="0" y1="338" x2="0" y2="366" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#1C0F12"/><stop offset="1" stop-color="#6B3E26"/></linearGradient>
<linearGradient id="{u}glare" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8FA7FF" stop-opacity=".34"/><stop offset=".5" stop-color="#8FA7FF" stop-opacity=".06"/><stop offset="1" stop-color="#FFC98F" stop-opacity=".22"/></linearGradient>
<clipPath id="{u}face"><path d="{FACE}"/></clipPath><clipPath id="{u}lens"><path d="{LENS_L}"/><path d="{LENS_R}"/></clipPath><clipPath id="{u}hc"><path d="{HAIR}"/></clipPath>
<clipPath id="{u}eL"><path d="M208 356C216 343 232 338 246 340C256 342 264 348 268 357C258 365 244 368 230 367C220 366 212 362 208 356Z"/></clipPath>
<clipPath id="{u}eR"><path d="M392 356C384 343 368 338 354 340C344 342 336 348 332 357C342 365 356 368 370 367C380 366 388 362 392 356Z"/></clipPath>'''


def _eye(u, side):
    cx = 234 if side == "L" else 358
    white = "#B9A6C4" if side == "L" else "#F2E4DA"
    shape = {"L": "M208 356C216 343 232 338 246 340C256 342 264 348 268 357C258 365 244 368 230 367C220 366 212 362 208 356Z",
             "R": "M392 356C384 343 368 338 354 340C344 342 336 348 332 357C342 365 356 368 370 367C380 366 388 362 392 356Z"}[side]
    lid = {"L": "M203 358C212 342 230 335 247 337C259 339 267 346 271 357C262 347 252 343 242 343C228 343 214 349 203 358Z",
           "R": "M397 358C388 342 370 335 353 337C341 339 333 346 329 357C338 347 348 343 358 343C372 343 386 349 397 358Z"}[side]
    return (f'<g class="wink"><path d="{shape}" fill="{white}"/><g clip-path="url(#{u}e{side})"><circle cx="{cx}" cy="352" r="13.5" fill="url(#{u}iris)"/><circle cx="{cx}" cy="352" r="6" fill="#0A0508"/>'
            f'<path d="M200 334H400V345C370 338 330 340 300 346C270 340 230 338 200 345Z" fill="#1A0E22" fill-opacity=".45"/></g>'
            f'<circle cx="{cx + 5}" cy="347" r="3.4" fill="#fff"/><circle cx="{cx - 5}" cy="357" r="1.6" fill="#FFD9A8" fill-opacity=".8"/><path d="{lid}" fill="#120B1A"/></g>')


def portrait(u="p"):
    o = []
    # neck and tee
    o.append(f'<path d="M206 480L204 604C240 640 360 640 396 604L394 480Z" fill="url(#{u}neck)"/><path d="M206 506C236 566 282 590 322 590C356 588 384 566 394 540V500L206 490Z" fill="#2A1B3D" fill-opacity=".62"/>'
             f'<path d="M352 590C368 578 382 560 393 536L396 604C386 614 374 621 360 626Z" fill="#E59A72" fill-opacity=".75"/>')
    o.append(f'<path d="{TEE}" fill="url(#{u}tee)"/><path d="M214 592C240 622 268 634 300 634C332 634 360 622 386 592L398 600C370 640 336 652 300 652C264 652 230 640 202 600Z" fill="#22343C"/>'
             '<path d="M386 592L398 600C370 640 336 652 300 652" stroke="#A9C09A" stroke-opacity=".6" stroke-width="2.4"/>'
             '<path d="M96 640C84 684 82 724 86 760M508 640C520 684 522 724 518 760" stroke="#0F1A26" stroke-opacity=".55" stroke-width="3"/>'
             '<path d="M430 622C500 636 590 646 640 690C600 668 520 654 440 648Z" fill="#B5C79A" fill-opacity=".45"/><path d="M250 700C290 690 330 690 372 704M212 730C250 716 280 716 300 722" stroke="#16252F" stroke-opacity=".5" stroke-width="4" stroke-linecap="round"/>')
    # ears
    o.append('<path d="M160 326C146 314 132 322 132 346C133 378 146 410 164 416Z" fill="#4C3159"/><path d="M152 342C143 342 142 356 146 370C149 382 154 392 160 396" stroke="#2D1C3E" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M440 326C454 314 468 322 468 346C467 378 454 410 436 416Z" fill="#F0AE82"/><path d="M448 342C457 342 458 356 454 370C451 382 446 392 440 396" stroke="#A85A4C" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M462 330C468 340 468 366 458 392" stroke="#FFE3C0" stroke-width="2.4" stroke-linecap="round"/>')
    # face: night side first, then the lamp's light in one confident shape
    o.append(f'<path d="{FACE}" fill="url(#{u}skin)"/><g clip-path="url(#{u}face)">'
             '<path d="M150 170H292C286 214 288 250 296 292C290 316 288 330 290 344C284 372 276 398 270 418C268 432 278 440 296 444C290 470 286 520 292 570H150Z" fill="#4A2F5E" fill-opacity=".72"/>'
             f'<g class="lamp"><path d="M318 176C312 216 312 254 322 292C318 316 316 336 320 352C322 380 330 402 338 416C344 428 336 440 322 442C330 470 330 520 326 570H460V176Z" fill="url(#{u}lit)" fill-opacity=".62"/>'
             '<path d="M398 262C420 280 436 310 438 348C438 392 426 440 404 480C413 440 413 410 406 388C418 350 416 304 398 262Z" fill="#FFE0B4" fill-opacity=".62"/>'
             # the small lit triangle on the dark cheek
             '<path d="M204 398C220 403 238 403 254 397C250 412 240 428 230 434C216 430 206 414 204 398Z" fill="#C97F72" fill-opacity=".45"/></g>'
             # brow and socket shadow
             '<path d="M180 300C210 288 262 290 296 308C330 290 390 288 420 300L416 330C380 318 340 320 312 334L300 338L288 334C260 320 220 318 184 330Z" fill="#3A2350" fill-opacity=".34"/>'
             # hair's shadow on the forehead
             '<path d="M150 180H450V286C442 262 430 246 412 238C400 238 390 228 372 230C360 222 344 226 326 220C310 228 298 219 284 224C268 220 254 230 238 228C224 236 212 234 204 242C186 254 176 270 168 294H150Z" fill="#2E1D45" fill-opacity=".5"/>'
             # jaw: stubble that thickens from the sideburn into the beard
             f'<path d="M150 330H176C180 402 200 448 246 474L236 540C196 520 168 480 158 430Z" fill="url(#{u}sL)"/><path d="M150 350H164C170 420 190 470 234 506L230 540C196 520 168 480 158 430Z" fill="url(#{u}sL)"/>'
             f'<path d="M450 330H424C420 402 400 448 354 474L364 540C404 520 432 480 442 430Z" fill="url(#{u}sR)"/><path d="M450 350H436C430 420 410 470 366 506L370 540C404 520 432 480 442 430Z" fill="url(#{u}sR)"/>'
             f'<path d="M150 220C178 226 192 250 190 286C189 320 182 344 170 362H146Z" fill="url(#{u}fL)"/><path d="M450 220C424 224 412 244 412 280C413 318 420 344 432 362H456Z" fill="url(#{u}fL)"/></g>')
    # nose
    o.append('<path d="M294 330C290 360 282 392 270 412C264 424 272 434 286 432C292 438 306 438 314 432C300 430 294 420 294 402Z" fill="#3E2650" fill-opacity=".5"/>'
             '<path d="M276 428C282 436 290 434 296 432C300 437 308 437 313 432C320 436 328 434 332 426" stroke="#3A1F33" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M305 352C308 372 310 390 313 404C314 411 311 416 307 416C303 402 302 372 305 352Z" fill="#FFE2BE" fill-opacity=".7"/><path d="M330 420C334 412 332 402 326 396" stroke="#B9654F" stroke-width="2.6" stroke-linecap="round"/>')
    # mouth, chin beard, moustache
    o.append('<path d="M260 487C282 481 318 480 343 477C336 500 318 511 300 511C283 511 269 504 260 487Z" fill="#8E4650"/><path d="M302 484L341 479C334 499 318 510 302 510Z" fill="#C46E62"/><path d="M260 487C284 494 322 493 345 475" stroke="#2A0F1C" stroke-width="3.400" stroke-linecap="round"/><path d="M345 475C349 473 351 469 351 465" stroke="#7A3A3C" stroke-width="2.600" stroke-linecap="round"/>'
             f'<path d="{CHIN}" fill="#130D22"/><path d="M326 577C346 570 372 552 381 526C384 514 383 506 382 500C376 512 366 518 352 520C360 540 350 562 326 577Z" fill="#5A2F34"/>'
             f'<path d="{MOUST}" fill="#130D22"/><path d="M314 440C334 438 356 450 368 474C372 484 376 494 382 502C364 498 352 486 340 478C330 473 320 471 312 471C320 462 320 450 314 440Z" fill="#6A3A38"/>'
             '<path d="M330 446L338 466M346 452L356 474M358 462L368 486M318 444L322 462M272 444L262 466M256 452L244 476M286 440L282 462" stroke="#2A1628" stroke-width="2.4" stroke-linecap="round"/>'
             '<path d="M352 530L346 552M364 520L362 540M338 536L332 560M320 540L317 564" stroke="#8E5248" stroke-opacity=".8" stroke-width="2.2" stroke-linecap="round"/><path d="M262 532L268 556M282 540L285 564" stroke="#2F2248" stroke-width="2.2" stroke-linecap="round"/>')
    # eyes and brows
    o.append(_eye(u, "L") + _eye(u, "R"))
    o.append('<path d="M190 308C206 290 244 284 282 300C287 303 287 310 281 311C250 302 216 304 196 316C190 318 187 313 190 308Z" fill="#110B1E"/>'
             '<path d="M411 303C395 283 355 277 318 296C313 299 313 306 319 307C350 296 384 298 405 311C411 313 414 308 411 303Z" fill="#1E1220"/>')
    # glasses
    o.append(f'<path d="{LENS_L}" fill="url(#{u}glare)"/><path d="{LENS_R}" fill="url(#{u}glare)"/><g clip-path="url(#{u}lens)"><path d="M186 310H232L206 388H180Z" fill="#A9BAFF" fill-opacity=".13"/><path d="M372 310H392L364 388H344Z" fill="#FFE2B8" fill-opacity=".17"/>'
             '<g class="flare"><path d="M560 300H610L570 396H520Z" fill="#FFD9A0" fill-opacity=".5"/><path d="M628 300H640L600 396H588Z" fill="#FFD9A0" fill-opacity=".4"/></g></g>'
             f'<path d="{LENS_L}" stroke="#0A0714" stroke-width="8" stroke-linejoin="round"/><path d="{LENS_R}" stroke="#0A0714" stroke-width="8" stroke-linejoin="round"/>'
             '<path d="M285 332C292 325 308 325 315 332" stroke="#0A0714" stroke-width="7.5"/><path d="M187 324L160 332M413 324L441 332" stroke="#0A0714" stroke-width="7.5" stroke-linecap="round"/>'
             '<path d="M322 314.500L402 311.500C408 312 412 315 413 320" stroke="#FFC48F" stroke-width="1.8" stroke-linecap="round"/><path d="M197 311.500L276 314.500" stroke="#7E8CE0" stroke-opacity=".7" stroke-width="1.6" stroke-linecap="round"/><path d="M410 344L407 366" stroke="#FFC48F" stroke-opacity=".8" stroke-width="1.8" stroke-linecap="round"/>')
    # hair: the mass, then four locks swept up and over, each catching its own light
    o.append(f'<path d="{HAIR}" fill="url(#{u}hair)"/><g clip-path="url(#{u}hc)">')
    for d, fill, _ in LOCKS:
        o.append(f'<path d="{d}" fill="{fill}"/>')
    o.append('<g fill="#0B0819" fill-opacity=".8"><path d="M233 166C228 192 228 206 236 214C230 214 222 217 216 220C212 200 218 176 233 166Z"/><path d="M293 160C288 184 290 198 300 208C292 207 284 208 277 208C272 190 278 170 293 160Z"/>'
             '<path d="M362 160C358 186 362 202 374 214C366 211 358 210 350 209C344 190 348 170 362 160Z"/><path d="M429 184C426 206 429 224 437 246C430 236 424 230 416 225C412 208 416 194 429 184Z"/></g>'
             '<g fill="#7F78CC" fill-opacity=".78"><path d="M197 226C184 176 206 124 246 78C222 126 206 170 207 208C205 218 201 224 197 226Z"/><path d="M220 196C219 172 228 148 242 128C233 152 228 174 227 192Z" fill-opacity=".55"/>'
             '<path d="M255 194C250 156 276 108 322 64C292 112 270 152 266 184C263 190 259 194 255 194Z"/><path d="M283 180C284 160 292 142 304 126C297 146 292 162 290 178Z" fill-opacity=".55"/></g>'
             '<g fill="#FFB888" fill-opacity=".92"><path d="M321 192C317 150 350 104 404 62C364 108 338 148 332 182C329 189 325 193 321 192Z"/><path d="M350 186C350 164 360 144 376 126C366 146 360 164 357 184Z" fill-opacity=".6"/>'
             '<path d="M394 200C392 164 418 130 464 108C430 136 410 164 405 192C402 198 398 202 394 200Z"/><path d="M421 200C421 182 430 168 442 156C434 172 430 186 428 202Z" fill-opacity=".6"/></g></g>')
    # rim lights: night on the left, the lamp on the right
    o.append('<path d="M152 236C146 214 146 192 150 172C155 138 178 112 206 97C224 87 240 76 254 59" stroke="#7C93FF" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M157 372C162 420 182 474 222 512" stroke="#6F86F5" stroke-opacity=".8" stroke-width="3" stroke-linecap="round"/><path d="M-66 720C-54 684 -20 660 40 643C90 628 140 618 180 604" stroke="#6F86F5" stroke-opacity=".7" stroke-width="3.4" stroke-linecap="round"/>'
             '<path d="M418 44C420 58 414 71 404 81C430 82 456 88 479 101C477 112 469 120 459 124C474 156 474 204 443 264" stroke="#FFD2A0" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M420 612C480 626 520 634 560 644C620 662 652 690 664 730" stroke="#FFE0B0" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


CSS = (".wink{transform-box:fill-box;transform-origin:center 60%;animation:wink 6.500s infinite}@keyframes wink{0%,94%,100%{transform:none}96.500%{transform:scaleY(.06)}}")
