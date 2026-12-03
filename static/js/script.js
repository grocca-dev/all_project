async function remplirCarte(selecteurCarte, nomPokemon) {
  const carte = document.querySelector(selecteurCarte);
  const reponse = await fetch(`https://pokeapi.co/api/v2/pokemon/${nomPokemon}`);
  const poke = await reponse.json();

  console.log([`https://pokeapi.co/api/v2/pokemon`])

  carte.querySelector(".card-title").textContent = poke.name;
  carte.querySelector("img").src = poke.sprites.other["official-artwork"].versions["generation-i"]["red-and-blue"].front_default;

  const paras = carte.querySelectorAll("p");
  paras[0].textContent = `Type : ${poke.types[0].type.name}`;
  paras[1].textContent = `Poids : ${poke.weight / 10} kg`;
  paras[2].textContent = `Attaque : ${poke.moves[1].move.name}`;
}

remplirCarte("#cosmic", "mewtwo");
remplirCarte("#solar", "poliwrath");
remplirCarte("#lunar", "lunala");
remplirCarte("#stellar", "dialga");