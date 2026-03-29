const url="https://spoonacular-recipe-food-nutrition-v1.p.rapidapi.com/recipes/random?tags=vegetarian%2Cdessert&number=1";
const factpara =  document.querySelector("#fact")
const btn =document.querySelector("#btn")

const getfact =async () => {
    console,log("getting data...")
    let response= await fetch(url);
    console.log(response.status)
    let data = await response.json();
    factpara.innerText = data[2].text;
    }
    
    btn . addEventListener("clink",getfact);