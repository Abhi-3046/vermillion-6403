"""
Vermillion Gallery - Database Population Script
Populates the gallery with all artists, artworks, and poems from the PDF reference
"""

import os
import sys
import mysql.connector
from mysql.connector import Error
import hashlib

# Ensure project root is on sys.path so `from config.settings import Config` works
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from config.settings import Config
import json

def generate_image_url(title, width=600, height=400):
    """Generate a placeholder image URL using picsum.photos service"""
    # Create a seed from the title hash to get consistent images
    seed = hashlib.md5(title.encode()).hexdigest()[:8]
    # Use picsum.photos - returns real JPG images from Unsplash
    return f'https://picsum.photos/{width}/{height}?random={seed}'

# Gallery content data
GALLERY_DATA = {
    "painters": [
        {
            "name": "Banksy",
            "country": "British",
            "period": "Contemporary",
            "birth_year": 1974,
            "death_year": None,
            "biography": "An anonymous England-based street artist, political activist, and film director whose satirical street art and subversive epigrams combine dark humour with graffiti executed in a distinctive stenciling technique.",
            "quote": "Art should comfort the disturbed and disturb the comfortable.",
            "artworks": [
                {
                    "title": "Girl with Balloon",
                    "year": 2002,
                    "medium": "Spray paint / Stencil",
                    "moods": "hope,loss",
                    "meaning": "Hope is fragile — it floats away just as you reach for it. The red heart-shaped balloon just out of a small girl's reach has become one of the most recognized symbols of fleeting hope in contemporary art.",
                    "location": "South Bank, London"
                },
                {
                    "title": "Flower Thrower",
                    "year": 2003,
                    "medium": "Spray paint / Stencil",
                    "moods": "protest,peace",
                    "meaning": "True protest is choosing love over violence. A masked figure in the posture of throwing a weapon instead hurls a bouquet of flowers — the most enduring image of non-violent resistance in street art.",
                    "location": "Jerusalem"
                },
                {
                    "title": "Napalm (Can't Beat That Feeling)",
                    "year": 2004,
                    "medium": "Screen print",
                    "moods": "war,grief",
                    "meaning": "War destroys childhood while corporations profit. Mickey Mouse and Ronald McDonald escort the Vietnamese girl from Nick Ut's Napalm photograph — a brutal collision of consumer joy and historical horror.",
                    "location": "Various"
                },
                {
                    "title": "One Nation Under CCTV",
                    "year": 2008,
                    "medium": "Spray paint",
                    "moods": "protest,identity",
                    "meaning": "We surrendered our privacy and called it security. Painted illegally under CCTV surveillance, then photographed by police — the act of creating the piece became part of its meaning.",
                    "location": "Newman Street, London"
                }
            ]
        },
        {
            "name": "Frida Kahlo",
            "country": "Mexican",
            "period": "Modern",
            "birth_year": 1907,
            "death_year": 1954,
            "biography": "A Mexican painter known for her many portraits, self-portraits, and works inspired by the nature and artifacts of Mexico. Known for depicting pain, identity, postcolonialism, gender, class, and race in Mexican society with unflinching honesty.",
            "quote": "I paint my own reality. The only thing I know is that I paint because I need to, and I paint whatever passes through my head without any other consideration.",
            "artworks": [
                {
                    "title": "The Two Fridas",
                    "year": 1939,
                    "medium": "Oil on canvas",
                    "moods": "identity,grief,love",
                    "meaning": "Identity torn between two worlds — loved and unloved self. Two versions of Frida sit side by side, hearts exposed and connected by a single vein: one heart whole, one cut open and bleeding.",
                    "location": "Museo de Arte Moderno, Mexico City"
                },
                {
                    "title": "The Broken Column",
                    "year": 1944,
                    "medium": "Oil on masonite",
                    "moods": "pain,resilience",
                    "meaning": "A body that refused to stop. Her spine replaced by a crumbling Ionic column, her body pierced by nails, tears running down her face — and yet she stands.",
                    "location": "Museo Dolores Olmedo, Mexico City"
                },
                {
                    "title": "Self-Portrait with Thorn Necklace and Hummingbird",
                    "year": 1940,
                    "medium": "Oil on canvas",
                    "moods": "pain,identity",
                    "meaning": "Suffering worn as decoration, resilience as beauty. A thorn necklace draws blood at her neck while a dead hummingbird hangs from it.",
                    "location": "Nickolas Muray Collection, USA"
                }
            ]
        },
        {
            "name": "Pablo Picasso",
            "country": "Spanish",
            "period": "Modern",
            "birth_year": 1881,
            "death_year": 1973,
            "biography": "A Spanish painter, sculptor, printmaker, ceramicist and theatre designer regarded as one of the most influential artists of the 20th century. Co-founder of the Cubist movement and creator of the defining anti-war artwork Guernica.",
            "quote": "Every act of creation is first an act of destruction.",
            "artworks": [
                {
                    "title": "Guernica",
                    "year": 1937,
                    "medium": "Oil on canvas",
                    "moods": "war,grief,rage",
                    "meaning": "The horrors of war made permanent and undeniable. Painted in response to the Nazi bombing of the Basque town of Guernica, it depicts fragmented figures, a screaming horse, a grieving mother.",
                    "location": "Museo Reina Sofia, Madrid"
                },
                {
                    "title": "The Weeping Woman",
                    "year": 1937,
                    "medium": "Oil on canvas",
                    "moods": "grief,pain",
                    "meaning": "Grief has no single face — it distorts everything. Painted as a companion to Guernica, it shows a woman pressing a handkerchief to her shattered face.",
                    "location": "Tate Modern, London"
                },
                {
                    "title": "Dove of Peace",
                    "year": 1949,
                    "medium": "Lithograph",
                    "moods": "peace,hope",
                    "meaning": "One simple line became the world's symbol for peace. Picasso's lithograph of a dove became the universal icon of pacifism.",
                    "location": "Various (mass reproduced)"
                }
            ]
        },
        {
            "name": "Vincent van Gogh",
            "country": "Dutch",
            "period": "Classical",
            "birth_year": 1853,
            "death_year": 1890,
            "biography": "A Dutch Post-Impressionist painter who posthumously became one of the most famous and influential figures in Western art. Created about 860 oil paintings in a decade, known for raw emotional power and bold use of color.",
            "quote": "I dream of painting and then I paint my dream.",
            "artworks": [
                {
                    "title": "The Starry Night",
                    "year": 1889,
                    "medium": "Oil on canvas",
                    "moods": "wonder,hope,melancholy",
                    "meaning": "The sky as seen by someone for whom the world is almost too intense to bear. Painted from his room in the asylum, the swirling night sky is both turbulent and transcendent.",
                    "location": "Museum of Modern Art, New York"
                },
                {
                    "title": "Sorrowing Old Man (At Eternity's Gate)",
                    "year": 1890,
                    "medium": "Oil on canvas",
                    "moods": "grief,pain",
                    "meaning": "Grief so heavy the body folds under it. An old man sits with his face buried in his hands — the posture of a person utterly undone.",
                    "location": "Kroller-Muller Museum, Netherlands"
                },
                {
                    "title": "Wheat Field with Crows",
                    "year": 1890,
                    "medium": "Oil on canvas",
                    "moods": "melancholy,freedom",
                    "meaning": "Turbulence, freedom, and the shadow of ending — all at once. One of the last paintings van Gogh made.",
                    "location": "Van Gogh Museum, Amsterdam"
                },
                {
                    "title": "The Potato Eaters",
                    "year": 1885,
                    "medium": "Oil on canvas",
                    "moods": "grief,identity",
                    "meaning": "Dignity lives in poverty — these hands earned every bite. A family of peasants eat their modest meal by lamplight.",
                    "location": "Van Gogh Museum, Amsterdam"
                }
            ]
        },
        {
            "name": "Edvard Munch",
            "country": "Norwegian",
            "period": "Classical",
            "birth_year": 1863,
            "death_year": 1944,
            "biography": "A Norwegian painter whose best known work, The Scream, has become one of the most iconic images of world art. His work explores anxiety, illness, and death.",
            "quote": "From my rotting body, flowers shall grow and I am in them and that is eternity.",
            "artworks": [
                {
                    "title": "The Scream",
                    "year": 1893,
                    "medium": "Oil, tempera and pastel on cardboard",
                    "moods": "rage,pain,wonder",
                    "meaning": "The overwhelming dread of modern existence. A figure with an agonized expression stands against a blood-red sky on a bridge, hands pressed to face, mouth open in a silent scream.",
                    "location": "National Museum, Oslo"
                },
                {
                    "title": "Madonna",
                    "year": 1894,
                    "medium": "Oil on canvas",
                    "moods": "love,melancholy",
                    "meaning": "Life, death, and desire collapsed into one face. A woman with closed eyes and flowing hair stands in an almost religious posture.",
                    "location": "National Museum, Oslo"
                }
            ]
        }
    ],
    "poets": [
        {
            "name": "Rumi",
            "country": "Persian",
            "period": "Classical",
            "birth_year": 1207,
            "death_year": 1273,
            "biography": "A 13th-century Persian poet, Sufi mystic, jurist, and theologian whose works are widely read today in translation. His poetry is united by a search for divine love and human unity.",
            "quote": "Out beyond ideas of wrongdoing and rightdoing, there is a field. I'll meet you there.",
            "poems": [
                {
                    "title": "The Guest House",
                    "year": 1250,
                    "source": "Masnavi, Book V",
                    "moods": "grief,hope,wonder",
                    "meaning": "Every emotion — even pain — is a visitor worth welcoming. Rumi asks us to receive each feeling that arrives as an unexpected guest."
                },
                {
                    "title": "Out Beyond Ideas",
                    "year": 1250,
                    "source": "Divan-e Shams-e Tabrizi",
                    "moods": "peace,wonder,love",
                    "meaning": "There is a field beyond right and wrong — meet me there. Perhaps the most quoted Rumi poem in the modern world."
                },
                {
                    "title": "Don't Grieve",
                    "year": 1250,
                    "source": "Masnavi",
                    "moods": "grief,hope",
                    "meaning": "Anything you lose comes back in another form. A poem of radical consolation — the reed cut from the reed bed cries, but that very crying becomes music."
                }
            ]
        },
        {
            "name": "Khalil Gibran",
            "country": "Lebanese-American",
            "period": "Modern",
            "birth_year": 1883,
            "death_year": 1931,
            "biography": "A Lebanese-American writer, poet, and visual artist. His 1923 book The Prophet is one of the best-selling books of the 20th century.",
            "quote": "Your children are not your children. They are the sons and daughters of Life's longing for itself.",
            "poems": [
                {
                    "title": "On Love",
                    "year": 1923,
                    "source": "The Prophet",
                    "moods": "love,pain,wonder",
                    "meaning": "Love possesses nothing and is possessed by nothing — it is its own country. Gibran's vision of love is demanding and liberating."
                },
                {
                    "title": "On Children",
                    "year": 1923,
                    "source": "The Prophet",
                    "moods": "love,freedom,wonder",
                    "meaning": "Your children are not yours — they belong to life itself. Parents are the bow, children are the living arrows."
                },
                {
                    "title": "On Pain",
                    "year": 1923,
                    "source": "The Prophet",
                    "moods": "pain,resilience,wonder",
                    "meaning": "Pain is the physician inside you, healing what you cannot see. Much of your pain is self-chosen."
                }
            ]
        },
        {
            "name": "Langston Hughes",
            "country": "American",
            "period": "Modern",
            "birth_year": 1902,
            "death_year": 1967,
            "biography": "An American poet, social activist, novelist, and playwright. One of the earliest innovators of jazz poetry, he is best known for his work during the Harlem Renaissance.",
            "quote": "Life is for the living. Death is for the dead. Let life be like music. And death a note unsaid.",
            "poems": [
                {
                    "title": "A Dream Deferred",
                    "year": 1951,
                    "source": "Montage of a Dream Deferred",
                    "moods": "hope,rage,loss",
                    "meaning": "What happens to a dream when the world keeps saying not yet? Hughes asks whether a deferred dream dries up, festers, sags — or explodes."
                },
                {
                    "title": "I Dream a World",
                    "year": 1945,
                    "source": "Street Scene (musical)",
                    "moods": "hope,peace,identity",
                    "meaning": "A world where no one laughs at another's pain. Hughes imagines a world of love and freedom where greed no longer warps the soul."
                },
                {
                    "title": "Mother to Son",
                    "year": 1922,
                    "source": "The Crisis Magazine",
                    "moods": "resilience,love,grief",
                    "meaning": "Life is hard stairs, but you keep climbing anyway. A mother tells her son: life ain't been no crystal stair."
                }
            ]
        },
        {
            "name": "Emily Dickinson",
            "country": "American",
            "period": "Classical",
            "birth_year": 1830,
            "death_year": 1886,
            "biography": "An American poet who lived almost entirely in seclusion. Now regarded as one of the most important American poets, known for unconventional style and compression of enormous feeling into very few words.",
            "quote": "I am nobody! Who are you? Are you nobody, too? Then there's a pair of us — don't tell!",
            "poems": [
                {
                    "title": "Hope is the Thing with Feathers",
                    "year": 1861,
                    "source": "Poem 254 (Franklin numbering)",
                    "moods": "hope,wonder",
                    "meaning": "Hope never asks for anything — it just keeps singing. Hope lives in the soul like a bird that perches and sings ceaselessly."
                },
                {
                    "title": "Because I Could Not Stop for Death",
                    "year": 1863,
                    "source": "Poem 479 (Franklin numbering)",
                    "moods": "wonder,peace,melancholy",
                    "meaning": "Death is not an ending — it is a quiet carriage ride into eternity. Death is personified as a courteous gentleman."
                },
                {
                    "title": "I'm Nobody! Who Are You?",
                    "year": 1861,
                    "source": "Poem 288 (Franklin numbering)",
                    "moods": "identity,freedom,joy",
                    "meaning": "The freedom of being unseen by the world. Dickinson celebrates anonymity over celebrity, privacy over fame."
                }
            ]
        },
        {
            "name": "Maya Angelou",
            "country": "American",
            "period": "Contemporary",
            "birth_year": 1928,
            "death_year": 2014,
            "biography": "An American poet, memoirist, and civil rights activist. Her 1969 memoir I Know Why the Caged Bird Sings made literary history as the first nonfiction bestseller by an African American woman.",
            "quote": "You may write me down in history with your bitter, twisted lies. You may trod me in the very dirt. But still, like dust, I'll rise.",
            "poems": [
                {
                    "title": "Still I Rise",
                    "year": 1978,
                    "source": "And Still I Rise (collection)",
                    "moods": "resilience,rage,identity",
                    "meaning": "You can bury me in history's dirt and I will still rise. A poem of defiant joy — rising from the racist, sexist, violent history."
                },
                {
                    "title": "Phenomenal Woman",
                    "year": 1978,
                    "source": "And Still I Rise (collection)",
                    "moods": "identity,love,wonder",
                    "meaning": "Power lives in how you carry yourself, not what the world tells you. Angelou's speaker is not conventionally beautiful and does not apologize for it."
                },
                {
                    "title": "Caged Bird",
                    "year": 1983,
                    "source": "Shaker, Why Don't You Sing? (collection)",
                    "moods": "freedom,grief,hope",
                    "meaning": "The bird that sings despite the bars. A free bird and a caged bird are placed side by side — one soars, the other can only sing."
                }
            ]
        },
        {
            "name": "Pablo Neruda",
            "country": "Chilean",
            "period": "Modern",
            "birth_year": 1904,
            "death_year": 1973,
            "biography": "A Chilean poet and diplomat who won the Nobel Prize for Literature in 1971. His poetic style ranged from wildly erotic love poems to great political manifestos.",
            "quote": "I want to do with you what spring does with the cherry trees.",
            "poems": [
                {
                    "title": "Tonight I Can Write",
                    "year": 1924,
                    "source": "Twenty Love Poems and a Song of Despair",
                    "moods": "loss,love,melancholy",
                    "meaning": "The ache of losing someone you still love. Tonight he can write the saddest lines — she loved him and he loved her, but the night is vast."
                },
                {
                    "title": "Ode to My Socks",
                    "year": 1956,
                    "source": "Odas Elementales",
                    "moods": "joy,wonder",
                    "meaning": "Wonder in the ordinary — beauty lives in small things. A Chilean peasant woman knits Neruda two socks of pure wool."
                },
                {
                    "title": "If You Forget Me",
                    "year": 1952,
                    "source": "The Captain's Verses",
                    "moods": "love,identity,loss",
                    "meaning": "Love that is honest enough to be conditional. If you go, he goes. If you stay, he stays."
                }
            ]
        }
    ]
}

def populate_database():
    """Populate the Vermillion Gallery database with all artists, artworks, and poems"""
    
    try:
        # Create connection
        connection = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )
        
        cursor = connection.cursor()
        
        print("=" * 60)
        print("VERMILLION GALLERY - DATABASE POPULATION")
        print("=" * 60)
        
        # Insert painters and artworks
        print("\n[1] Inserting painters and artworks...")
        painter_count = 0
        artwork_count = 0
        
        for painter in GALLERY_DATA["painters"]:
            # Insert painter (match schema column names)
            painter_query = """
            INSERT INTO artists (name, type, nationality, birth_year, death_year, bio, famous_quote, photo_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            painter_values = (
                painter.get("name"),
                "painter",
                painter.get("country"),
                painter.get("birth_year"),
                painter.get("death_year"),
                painter.get("biography"),
                painter.get("quote"),
                None
            )
            cursor.execute(painter_query, painter_values)
            artist_id = cursor.lastrowid
            painter_count += 1
            
            # Insert artworks
            for artwork in painter["artworks"]:
                artwork_query = """
                INSERT INTO artworks (title, artist_id, image_url, thumbnail_url, year, medium, location, meaning, mood_tags, era, is_wander)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                artwork_image = generate_image_url(artwork.get("title"))
                artwork_values = (
                    artwork.get("title"),
                    artist_id,
                    artwork_image,
                    artwork_image,
                    str(artwork.get("year")),
                    artwork.get("medium"),
                    artwork.get("location"),
                    artwork.get("meaning"),
                    artwork.get("moods"),
                    painter.get("period") if painter.get("period") in ("Classical", "Modern", "Contemporary") else "Modern",
                    1
                )
                cursor.execute(artwork_query, artwork_values)
                artwork_count += 1
            
            print(f"  [OK] {painter['name']} - {len(painter['artworks'])} artworks")
        
        print(f"\n  Total: {painter_count} painters, {artwork_count} artworks")
        
        # Insert poets and poems
        print("\n[2] Inserting poets and poems...")
        poet_count = 0
        poem_count = 0
        
        for poet in GALLERY_DATA["poets"]:
            # Insert poet (match schema column names)
            poet_query = """
            INSERT INTO artists (name, type, nationality, birth_year, death_year, bio, famous_quote, photo_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            poet_values = (
                poet.get("name"),
                "poet",
                poet.get("country"),
                poet.get("birth_year"),
                poet.get("death_year"),
                poet.get("biography"),
                poet.get("quote"),
                None
            )
            cursor.execute(poet_query, poet_values)
            artist_id = cursor.lastrowid
            poet_count += 1
            
            # Insert poems
            for poem in poet["poems"]:
                poem_query = """
                INSERT INTO poems (title, poet_id, teaser, full_text, meaning, mood_tags, genre, is_wander)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """
                teaser = (poem.get("meaning") or "")[:200]
                full_text = poem.get("meaning") or ""
                poem_values = (
                    poem.get("title"),
                    artist_id,
                    teaser,
                    full_text,
                    poem.get("meaning"),
                    poem.get("moods"),
                    poem.get("genre") if poem.get("genre") else "Free Verse",
                    1
                )
                cursor.execute(poem_query, poem_values)
                poem_count += 1
            
            print(f"  [OK] {poet['name']} - {len(poet['poems'])} poems")
        
        print(f"\n  Total: {poet_count} poets, {poem_count} poems")
        
        # Commit all changes
        connection.commit()
        
        print("\n" + "=" * 60)
        print("DATABASE POPULATION COMPLETE")
        print("=" * 60)
        print(f"\nSummary:")
        print(f"  Artists:   {painter_count + poet_count} ({painter_count} painters + {poet_count} poets)")
        print(f"  Artworks:  {artwork_count}")
        print(f"  Poems:     {poem_count}")
        print(f"  Total:     {painter_count + poet_count + artwork_count + poem_count} items")
        print("\nThe gallery is ready to view!")
        print("Visit: http://localhost:5000")
        print("=" * 60)
        
    except Error as e:
        print(f"\nERROR: {e}")
        print("\nTroubleshooting:")
        print("  1. Verify MySQL is running")
        print("  2. Check database credentials in config/.env")
        print("  3. Ensure database tables exist (run database/setup_db.py)")
        
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    populate_database()
