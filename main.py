from pyscript import document

def create_artwork():
    artwork = document.querySelector("#artwork")

    artwork.innerHTML = """
    <svg viewBox="0 0 800 800" width="100%">
        <defs>
            <radialGradient id="petal">
                <stop offset="0%" stop-color="#F6B2C9"/>
                <stop offset="65%" stop-color="#D94F83"/>
                <stop offset="100%" stop-color="#762344"/>
            </radialGradient>
        </defs>

        <g transform="translate(400 400)">
            <g fill="url(#petal)" stroke="#762344" stroke-width="2">
                <ellipse cx="0" cy="-115" rx="75" ry="145"/>
                <ellipse cx="0" cy="-115" rx="75" ry="145" transform="rotate(72)"/>
                <ellipse cx="0" cy="-115" rx="75" ry="145" transform="rotate(144)"/>
                <ellipse cx="0" cy="-115" rx="75" ry="145" transform="rotate(216)"/>
                <ellipse cx="0" cy="-115" rx="75" ry="145" transform="rotate(288)"/>
            </g>
            <circle r="35" fill="#FFD45C"/>
        </g>
    </svg>
    """

create_artwork()
