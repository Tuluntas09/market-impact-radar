export const fixtureNews = [
  {id:"n1",source:"Central Bank Bulletin",time:"Jul 5 · 08:30",title:"Central bank keeps policy rate unchanged",summary:"The policy committee maintained its benchmark interest rate and emphasized data-dependent decisions.",category:"Central bank",impacts:[
    {symbol:"USD/TRY",assetSymbol:"USDTRY",relation:"currency",confidence:"high",explanation:"Policy-rate decisions are directly relevant to interest-rate differentials reflected in USD/TRY."},
    {symbol:"BIST Bankacılık",assetSymbol:"XBANK",relation:"sector",confidence:"high",explanation:"Interest rates are relevant to bank funding conditions and sector-level margins."},
    {symbol:"BIST 100",assetSymbol:"XU100",relation:"macro",confidence:"medium",explanation:"Domestic rate conditions have broad macro relevance for companies in the BIST 100."}]},
  {id:"n2",source:"Statistics Desk",time:"Jul 5 · 07:45",title:"Consumer inflation data released",summary:"The latest report describes changes across housing, food, and transport components.",category:"Inflation",impacts:[
    {symbol:"USD/TRY",assetSymbol:"USDTRY",relation:"macro",confidence:"high",explanation:"Inflation data is relevant to monetary conditions and the lira's macro backdrop."},
    {symbol:"BIST 100",assetSymbol:"XU100",relation:"macro",confidence:"medium",explanation:"Consumer prices can affect costs and demand across listed companies."},
    {symbol:"Gold",assetSymbol:"XAU",relation:"indirect",confidence:"low",explanation:"Inflation and real-rate discussion can be indirectly relevant to gold markets."}]},
  {id:"n3",source:"Company Disclosure",time:"Jul 4 · 16:20",title:"Garanti BBVA publishes quarterly disclosure",summary:"The bank reported quarterly operating and balance-sheet information.",category:"Company",impacts:[
    {symbol:"GARAN",assetSymbol:"GARAN",relation:"direct",confidence:"high",explanation:"The disclosure was published by Garanti BBVA and directly concerns the company."},
    {symbol:"BIST Bankacılık",assetSymbol:"XBANK",relation:"sector",confidence:"medium",explanation:"A large bank's disclosure can provide context for the broader banking sector."}]},
  {id:"n4",source:"Energy Wire",time:"Jul 4 · 14:05",title:"Oil supply update draws attention to Brent",summary:"An updated supply statement highlights production conditions and transport costs.",category:"Energy",impacts:[
    {symbol:"Brent Oil",assetSymbol:"BRENT",relation:"commodity",confidence:"high",explanation:"The supply update directly concerns conditions in the Brent oil market."},
    {symbol:"THYAO",assetSymbol:"THYAO",relation:"indirect",confidence:"medium",explanation:"Fuel is a significant airline cost, making oil-market conditions indirectly relevant to THYAO."}]},
  {id:"n5",source:"Commodities Desk",time:"Jul 4 · 11:10",title:"Gold market tracks real-rate discussion",summary:"Coverage focuses on real interest rates and currency conditions.",category:"Commodities",impacts:[
    {symbol:"Gold",assetSymbol:"XAU",relation:"commodity",confidence:"high",explanation:"The report directly discusses gold and the macro variables commonly associated with it."}]},
  {id:"n6",source:"FX Monitor",time:"Jul 4 · 09:00",title:"Currency markets digest regional data",summary:"Foreign-exchange markets reflect updated macroeconomic data.",category:"Currency",impacts:[
    {symbol:"USD/TRY",assetSymbol:"USDTRY",relation:"currency",confidence:"high",explanation:"The report directly covers the dollar-lira currency pair."},
    {symbol:"EUR/TRY",assetSymbol:"EURTRY",relation:"currency",confidence:"high",explanation:"The report directly covers the euro-lira currency pair."}]},
  {id:"n7",source:"Technology Ledger",time:"Jul 3 · 18:35",title:"Apple details new device platform",summary:"Apple outlined platform changes and an updated developer release schedule.",category:"Technology",impacts:[
    {symbol:"AAPL",assetSymbol:"AAPL",relation:"direct",confidence:"high",explanation:"The platform announcement comes from Apple and is directly relevant to the company."}]},
  {id:"n8",source:"Digital Assets Brief",time:"Jul 3 · 13:15",title:"Crypto network activity report published",summary:"A report summarizes recent activity across Bitcoin and Ethereum ecosystems.",category:"Crypto",impacts:[
    {symbol:"BTC",assetSymbol:"BTC",relation:"crypto",confidence:"high",explanation:"The network report directly covers the Bitcoin ecosystem."},
    {symbol:"ETH",assetSymbol:"ETH",relation:"crypto",confidence:"high",explanation:"The network report directly covers the Ethereum ecosystem."}]}
];

export const fixtureAssets = [
  {symbol:"XU100",name:"BIST 100",asset_type:"index"}, {symbol:"XBANK",name:"BIST Bankacılık",asset_type:"sector_index"},
  {symbol:"USDTRY",name:"USD/TRY",asset_type:"currency"}, {symbol:"EURTRY",name:"EUR/TRY",asset_type:"currency"},
  {symbol:"XAU",name:"Gold",asset_type:"commodity"}, {symbol:"BRENT",name:"Brent Oil",asset_type:"commodity"},
  {symbol:"BTC",name:"Bitcoin",asset_type:"crypto"}, {symbol:"ETH",name:"Ethereum",asset_type:"crypto"},
  {symbol:"THYAO",name:"Türk Hava Yolları",asset_type:"equity"}, {symbol:"GARAN",name:"Garanti BBVA",asset_type:"equity"},
  {symbol:"AKBNK",name:"Akbank",asset_type:"equity"}, {symbol:"AAPL",name:"Apple",asset_type:"equity"},
  {symbol:"TSLA",name:"Tesla",asset_type:"equity"}
];

export const normalizedFixtureNews = fixtureNews.map((item) => ({...item,provenanceStatus:"fixture",sourceType:"local_fixture"}));
