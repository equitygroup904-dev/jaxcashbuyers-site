"""Copy for the /avoiding-foreclosure/ FAQs and the town foreclosure pages (used by build.py).
Tuple: place, county, meta description (<=160), lead, body, faqs. {COURT} is filled in by county."""

SELL_LINK = '<a href="/get-a-cash-offer-today/">get a cash offer</a>'
HUD = '<a href="https://www.hud.gov/topics/avoiding_foreclosure" rel="noopener" target="_blank">HUD-approved housing counselor</a>'

FC_JAX_FAQS = [
    ("Can I still sell after I've been served?", "Usually, yes. Being served starts a court case. It doesn't take away your ownership. You can generally sell up to the auction if the sale pays off what's owed, or if the lender agrees to a short sale."),
    ("How long does foreclosure take in Florida?", "It varies a lot. Florida foreclosures go through a judge, so they often take months or longer. Don't count on a delay. Once a judge signs a final judgment, the sale can be only weeks away."),
    ("What if I owe more than the house is worth?", "Ask your lender about a short sale, where they accept less than the full balance. It needs their approval and takes time, so start early."),
    ("Is there a last chance to save the house?", "Florida law generally lets an owner stop the sale by paying the full amount in the judgment until the clerk files the certificate of sale, or a later time if the judgment gives one. Ask an attorney right away if you're that close."),
    ("What happens to money left over after the auction?", "If the house sells for more than what's owed, the owner of record can usually claim the extra after other lienholders who filed on time are paid. You can file with the clerk yourself."),
    ("Do you charge anything to look at my situation?", "No. The call and the offer are free. Be careful with anyone who wants money up front to stop a foreclosure."),
]

FC_PAGES = {
    "st-augustine": ("St. Augustine", "St. Johns",
        "Behind on your mortgage in St. Augustine? See your options, the St. Johns County timeline and how to sell before the auction. (904) 750-3565.",
        "Got a letter from the bank or papers from the court? You still have choices. Here's what they are and how it works in St. Johns County.",
        f"""<h2>Your options in St. Augustine</h2>
<p>If you own a home in St. Augustine and you've fallen behind, start by finding out where you stand: how many payments you've missed, what it takes to catch up, and whether a case has been filed. St. Johns County foreclosure cases are handled at {{COURT}}, so if you've been served, that's the court on your papers.</p>
<h3>Keep the house</h3><p>Ask your loan servicer for a reinstatement amount, a repayment plan, forbearance or a loan modification. A {HUD} can help you apply for free.</p>
<h3>List it with an agent</h3><p>A well-kept St. Augustine house with equity may bring more on the open market. That works best when you have months, not weeks.</p>
<h3>Sell it as-is</h3><p>Listing is harder when the house needs work. Older homes near downtown can have aging roofs, wiring and foundations, and changes to the outside of a home in a historic district can need city approval first. We buy without asking you to fix any of it.</p>
<h2>When insurance is what put you behind</h2>
<p>Not every foreclosure starts with a lost job. When homeowners or flood insurance goes up, an escrow payment can jump with it. If that's what happened, ask your servicer for an escrow analysis and shop your policy before you decide to sell. If the new payment just doesn't work anymore, selling while you still have equity can beat waiting for the auction.</p>
<p>Want a number to compare? You can {SELL_LINK} or read about <a href="/sell-my-house-fast-saint-augustine/">selling a house fast in St. Augustine</a>.</p>""",
        [("Where are St. Augustine foreclosure auctions held?", "Online. The St. Johns County Clerk runs them at saintjohns.realforeclose.com on certain Thursdays at noon, not on the courthouse steps."),
         ("My house needs a lot of work. Can I still sell before the auction?", "Yes. We buy as-is, including older homes with roof, plumbing or foundation problems. What matters most is how much is owed and how much time is left."),
         ("Can I sell if I've already been served?", "Usually, yes. You own the house until the foreclosure sale is finished. Tell us the sale date if you have one so we know how fast we need to move."),
         ("Will selling stop the foreclosure?", "If the closing pays the loan in full before the sale, the lender has nothing left to foreclose on. The title company gets the payoff amount and sends the money.")]),

    "st-johns-county": ("St. Johns County", "St. Johns",
        "Facing foreclosure in St. Johns County? Learn the court process, HOA and CDD issues, and ways to sell before the sale date. (904) 750-3565.",
        "From Nocatee and Ponte Vedra to World Golf Village and Hastings, here's how foreclosure works in St. Johns County and what you can do about it.",
        f"""<h2>One county, very different situations</h2>
<p>A newer house in a planned community and an older place on acreage near Hastings can both end up in foreclosure, but the way out can look different. All of these cases go through the same court: {{COURT}}.</p>
<h3>Newer communities with an HOA or CDD</h3><p>Many St. Johns County neighborhoods have homeowners association dues, and some also have a Community Development District (CDD) charge on the property tax bill. When money gets tight, it's easy to pay the mortgage and skip the dues. Be careful: an association can place a lien and file its own foreclosure, even if your mortgage is current. Ask the association for a payment plan in writing.</p>
<h3>Homes with equity</h3><p>If you bought years ago, you may have more equity than you think. Find out what the house could sell for before you let it go to auction. With enough time, listing with an agent may net you the most.</p>
<h3>Rural homes, land and mobile homes</h3><p>In the southwest part of the county, well, septic and property condition can make it hard for a buyer to get a loan. We pay cash, so there's no lender on our side to say no.</p>
<h2>What to do this week</h2>
<ul><li>Open every letter and write down each deadline.</li><li>List everything owed: mortgage, second loans, HOA dues and property taxes.</li><li>Call your servicer and a {HUD}.</li><li>Get a market value from an agent and {SELL_LINK} from us, then compare.</li></ul>
<p>Live in the city? See <a href="/avoiding-foreclosure-st-augustine/">avoiding foreclosure in St. Augustine</a>. Near the beach? See <a href="/sell-my-house-fast-ponte-vedra-beach/">Ponte Vedra Beach</a>.</p>""",
        [("Can my HOA foreclose on me in St. Johns County?", "Yes, an association with a valid lien can file a foreclosure for unpaid dues in Florida. Those balances can be paid at closing if you sell."),
         ("How do I check if a case has been filed against me?", "Search your name in the St. Johns County Clerk's online court records, or call the Clerk's office at (904) 819-3600."),
         ("Do you buy houses all over St. Johns County?", "We look at houses across the county, including St. Augustine, Ponte Vedra Beach, Nocatee, World Golf Village and Hastings. We don't buy every house, but you'll get a straight answer."),
         ("What if there's a second mortgage or other liens?", "Tell us up front. The title company finds the liens and they get paid from the sale. If the total is more than the house is worth, the lenders may need to approve a short sale.")]),

    "orange-park": ("Orange Park", "Clay",
        "Behind on payments in Orange Park? Know the Clay County foreclosure steps, VA loan help, and how to sell before the sale. (904) 750-3565.",
        "Missed payments don't have to end at an auction. Here's how foreclosure works in Clay County and what Orange Park homeowners can do.",
        f"""<h2>Start with the type of loan you have</h2>
<p>With NAS Jacksonville just up the road, a lot of Orange Park homes were bought with VA loans. The help you can ask for depends on the loan, so check that first.</p>
<h3>VA loan</h3><p>Call your servicer, then call a VA loan technician at 877-827-3702. They can talk to the servicer for you at no cost. If you're on active duty, ask your base legal office about protections under the Servicemembers Civil Relief Act.</p>
<h3>FHA loan</h3><p>Ask your servicer which FHA loss mitigation options you qualify for, and get a {HUD} involved early.</p>
<h3>Conventional loan</h3><p>Ask about reinstatement, a repayment plan or a modification. Send every form they ask for and keep copies.</p>
<h2>If keeping the house won't work</h2>
<p>Sometimes the problem isn't a short rough patch. It's a transfer, a divorce, or one income where there used to be two. If you have time and the house shows well, list it. If you're short on time, or the roof, AC or kitchen needs money you don't have, we can make an as-is cash offer.</p>
<p>Clay County cases are handled at {{COURT}}, so that's where your papers will come from, not Orange Park. James Stallworth, who owns Jax Cash Buyers, is a Navy veteran and understands what a transfer can do to a mortgage.</p>
<p>Read our longer guide on <a href="/blog/stop-foreclosure-orange-park-fl/">how to stop foreclosure in Orange Park</a>, or see <a href="/sell-my-house-fast-orange-park/">how selling fast in Orange Park works</a>.</p>""",
        [("Can I sell a house with a VA loan that's in foreclosure?", "Usually, yes. The loan gets paid off at closing like any other. If the price won't cover the balance, the VA has a process for a short sale that your servicer has to approve."),
         ("Where are Clay County foreclosure sales held?", "Online at clay.realforeclose.com. The Clay County Clerk of Court runs the sales."),
         ("I got transfer orders and can't sell in time. What now?", "Call your servicer before you miss a payment and tell them about the orders. Then compare renting it out, listing it and a cash sale. We can work around your report date."),
         ("Do I need to fix the house before I sell?", "Not if you sell to us. We buy as-is and you can leave what you don't want.")]),

    "yulee": ("Yulee", "Nassau",
        "Facing foreclosure in Yulee? Learn how Nassau County cases work, your options, and how to sell before the auction. (904) 750-3565.",
        "Whether you're one payment behind or already have a court date, here's how foreclosure works in Nassau County and how to get ahead of it.",
        f"""<h2>What Yulee homeowners should know first</h2>
<p>Nassau County's Clerk of Court is right here in Yulee. If a foreclosure has been filed, your case is handled through {{COURT}}. You can call the Clerk's civil division at (904) 548-4606 to ask about a case, but they can't give legal advice.</p>
<h3>If you bought in one of the newer neighborhoods</h3><p>Yulee has grown fast. If you bought in the last few years, your equity may be thinner than you expect after an agent's commission and closing costs. Do the math early: take a realistic price, subtract the payoff, the selling costs and any HOA balance, and see what's left. If it's below zero, ask your lender about a modification or a short sale now.</p>
<h3>If you're on acreage or own a manufactured home</h3><p>These can be slower to sell because fewer buyers can get a loan on them. Check whether the home and the land are on one loan or two. We buy land and mobile homes on land, and we pay cash.</p>
<h3>If you work in Jacksonville or across the Georgia line</h3><p>A change in shifts, a layoff or a long commute that stopped making sense can put a mortgage behind quickly. Tell your servicer exactly what changed. Many hardship programs are based on that reason.</p>
<h2>Your four main choices</h2>
<ul><li><b>Catch up</b> with a reinstatement or repayment plan.</li><li><b>Change the loan</b> through a modification, with help from a {HUD}.</li><li><b>List it</b> if you have equity and time.</li><li><b>Sell for cash</b> if time is short or the house needs work. You can {SELL_LINK} here.</li></ul>
<p>More about us in your area: <a href="/sell-my-house-fast-yulee/">selling a house fast in Yulee</a>.</p>""",
        [("Where do Nassau County foreclosure auctions happen?", "Online at nassauclerk.realforeclose.com. The date and time are on the notice of sale, which also runs in a local newspaper."),
         ("I bought recently and have almost no equity. Can you help?", "Maybe. A regular cash sale may not cover the loan. Call us and we'll be honest about whether there's a way to make it work, or if you're better off talking to your lender about a short sale."),
         ("Do you buy mobile homes and land in Yulee?", "Yes, we look at manufactured homes on land, vacant lots and acreage in Nassau County."),
         ("How fast can you close?", "We can close in as little as 7 days once title is clear. With a sale date coming up, call as soon as you can, because the payoff and title work take time.")]),

    "fernandina-beach": ("Fernandina Beach", "Nassau",
        "Behind on a Fernandina Beach or Amelia Island home? See your foreclosure options and the Nassau County timeline. Call (904) 750-3565.",
        "Island homes come with island costs. If the payments have gotten away from you, here are your options before a Nassau County auction.",
        f"""<h2>Is it your home, a second home or a rental?</h2>
<p>On Amelia Island, that question changes your options.</p>
<h3>Your main home</h3><p>You have the most help available. Ask your servicer about loan modification, forbearance and repayment plans, and talk to a {HUD} for free.</p>
<h3>A second home or vacation rental</h3><p>Some relief programs only cover a home you live in. If a slow rental season or repairs put you behind, selling before a judgment is often the cleaner way out. We can buy with guests' furniture still in place, and you don't need to be in town to close.</p>
<h3>A condo</h3><p>Check what you owe the association too. Dues and special assessments can become a lien, and the association can foreclose on its own. Get a written balance before you list or sell.</p>
<h2>Protect the equity you've built</h2>
<p>If you've owned on the island for a long time, there may be real money in the house even if you're far behind. Letting it go to auction means giving up control of the price. With a few months to work with, a local agent may get you the most. If the house has storm damage, an old roof or insurance problems that scare off buyers, compare that with an as-is cash offer.</p>
<p>Foreclosure cases for Fernandina Beach go through Nassau County. Filings are handled by {{COURT}}. Sales are online.</p>
<p>You can {SELL_LINK}, or read about <a href="/sell-my-house-fast-fernandina-beach/">selling a house fast in Fernandina Beach</a>. We also help homeowners <a href="/avoiding-foreclosure-yulee/">avoid foreclosure in Yulee</a>.</p>""",
        [("I live out of state. Can I sell my Fernandina Beach house before the auction?", "Yes. The title company can usually handle signing by mail or with a notary where you live."),
         ("Can the condo association foreclose if I'm current on the mortgage?", "Yes, it can for unpaid dues or assessments. Ask for a payment plan right away, or plan to pay the balance from a sale."),
         ("What if the house was damaged and insurance hasn't paid?", "Tell us what happened and where the claim stands. We buy damaged houses as-is. Ask an attorney how a sale affects your open claim."),
         ("Will I get anything if it goes to auction?", "Possibly. If it sells for more than what's owed, the owner can usually claim what's left after other valid liens. Selling first lets you know the number before you agree.")]),

    "jacksonville-beach": ("Jacksonville Beach", "Duval",
        "Behind on payments in Jacksonville Beach? Options for houses, condos and rentals before a Duval County auction. Call (904) 750-3565.",
        "House, condo or rental near the ocean, the steps are the same: know your deadline, know your numbers, and act before the sale date.",
        f"""<h2>Condo, house or rental: what to check first</h2>
<h3>Condos</h3><p>Florida now requires structural inspections and reserve funding for many older condo buildings of three stories or more, and some owners have been hit with large special assessments. If that's what broke your budget, ask the association for a payment plan and get the total in writing. Unpaid assessments can lead to a second foreclosure on top of the bank's.</p>
<h3>Houses</h3><p>A Jacksonville Beach lot can be worth a lot even when the house on it is worn out. Before you accept any offer, including ours, find out what similar nearby homes and lots have sold for. We'll show you how we got our number.</p>
<h3>Rentals</h3><p>If a tenant stopped paying and you fell behind too, you don't have to finish an eviction before you sell. We buy with tenants in place.</p>
<h2>Your case is heard downtown, not at the beach</h2>
<p>Jacksonville Beach is its own city, but foreclosure is a county matter. Your case is filed at {{COURT}}. You can look it up in the Clerk's online system, called CORE, by name or case number. If you can't afford a lawyer, contact Jacksonville Area Legal Aid.</p>
<h2>Ways to stop it</h2>
<ul><li>Pay the past-due amount and fees to reinstate the loan.</li><li>Apply for a modification or repayment plan, with help from a {HUD}.</li><li>List it if there's time. Beach homes in good shape draw buyers.</li><li>{SELL_LINK[0:SELL_LINK.index('>')+1]}Get a cash offer</a> if the sale date is close or the place needs work.</li></ul>
<p>See also: <a href="/sell-my-house-fast-jacksonville-beach/">selling a house fast in Jacksonville Beach</a>.</p>""",
        [("Can I sell a condo that has a special assessment?", "Yes. The unpaid balance has to be dealt with at closing, either paid from your proceeds or worked into the deal. Bring us the association's written balance."),
         ("How do I find my foreclosure case online?", "Search the Duval County Clerk's CORE system by your name or case number. It shows filings, hearings and any sale date."),
         ("My tenants are still in the house. Is that a problem?", "Not for us. We buy rentals with tenants in place."),
         ("Is a cash offer lower than listing?", "Usually, yes. You trade some price for speed, no repairs and no commission. If you have time and the house is in good shape, listing may be the better move, and we'll tell you so.")]),

    "neptune-beach": ("Neptune Beach", "Duval",
        "Facing foreclosure in Neptune Beach? Protect your equity: options, reverse mortgage tips and the Duval timeline. (904) 750-3565.",
        "Many Neptune Beach owners have years of equity in their homes. If you've fallen behind, the goal is to protect it.",
        f"""<h2>Equity is your biggest advantage</h2>
<p>Neptune Beach is a small town where people tend to stay. If you've owned for a while, you may owe far less than the house is worth. That gives you choices that someone with no equity doesn't have, but only until the auction.</p>
<h3>Find out what you'd keep</h3><p>Ask your servicer for a payoff amount. Add any home equity line, taxes and liens. Compare that with what similar homes nearby have really sold for. The difference is what you're protecting.</p>
<h3>Borrow carefully</h3><p>Refinancing or a new loan may catch you up, but it can also put you right back here with a bigger payment. Talk to a {HUD} before you sign.</p>
<h2>If there's a reverse mortgage</h2>
<p>A reverse mortgage has no monthly payment, but it can still go into foreclosure. That can happen if property taxes or insurance aren't paid, if the owner moves out, or after the owner passes away. Family members often have limited time to pay it off or sell, so call the servicer right away and ask for the deadline in writing. If the house now belongs to an estate, our <a href="/selling-house-during-probate/">probate page</a> explains how a sale works.</p>
<h2>List it or sell it as-is?</h2>
<p>A Neptune Beach home in good condition will often do best with an agent, if you have the time. An as-is sale makes more sense when the house is dated, full of belongings, or the clock is almost out. We'll give you a number so you can compare. {SELL_LINK[0:SELL_LINK.index('>')+1]}Ask for an offer here</a>.</p>
<p>Neptune Beach cases are filed at {{COURT}}. More on <a href="/sell-my-house-fast-neptune-beach/">selling a house fast in Neptune Beach</a>.</p>""",
        [("My parent had a reverse mortgage and passed away. What do we do?", "Call the servicer, tell them, and ask what deadlines apply. You can usually pay the loan off or sell the house. If it's in probate, talk to the estate's attorney before signing anything."),
         ("I have equity. Won't I get it back after the auction?", "Not all of it. Auction prices can come in under market value, and fees and other liens get paid first. You'd also have to claim what's left through the clerk."),
         ("Someone offered to take over my deed and save my house. Is that safe?", "Be very careful. Never sign over your deed or pay up front based on a promise to stop foreclosure. Have an attorney read anything before you sign it, including a contract from us."),
         ("Can you close if the house is still full?", "Yes. Take what you want and leave the rest.")]),

    "atlantic-beach": ("Atlantic Beach", "Duval",
        "Behind on your Atlantic Beach mortgage? Help for Mayport families, landlords and owners before a Duval County auction. (904) 750-3565.",
        "Orders, a move, a vacant rental or just a hard year. Here's what Atlantic Beach homeowners can do before the sale date.",
        f"""<h2>Common ways Atlantic Beach owners fall behind</h2>
<h3>Two housing payments after a move</h3><p>Atlantic Beach sits next to Naval Station Mayport, and many owners keep the house as a rental when orders come. It works until the tenant leaves or the AC quits, and now you're paying for two places. If you have a VA loan, call a VA loan technician at 877-827-3702. If you're still on active duty, ask base legal what the Servicemembers Civil Relief Act does for you.</p>
<h3>Repairs that couldn't wait</h3><p>Salt air is hard on a house. A roof, windows or a re-pipe can eat up the mortgage money. If you're choosing between the repair and the payment, call the servicer before you miss one.</p>
<h3>A house nobody is living in</h3><p>Vacant houses cost money every month and can pick up code violations and liens. If you're already behind and the house is empty, waiting rarely helps.</p>
<h2>Pick your path</h2>
<ul><li><b>You want to stay:</b> ask for a repayment plan or modification and work with a {HUD}.</li><li><b>You want to keep it as a rental:</b> check that the rent really covers the payment, insurance and repairs, then ask the servicer how to catch up.</li><li><b>You want out and have time:</b> list it with a local agent.</li><li><b>You want out now:</b> we can make a cash offer on it as it sits, vacant or with a tenant.</li></ul>
<p>Atlantic Beach is in Duval County, so foreclosure cases are filed at {{COURT}}. Jax Cash Buyers is owned by James Stallworth, a Navy veteran. You can {SELL_LINK} or see <a href="/sell-my-house-fast-atlantic-beach/">how selling fast in Atlantic Beach works</a>.</p>""",
        [("I'm stationed somewhere else. Can I sell from there?", "Yes. The title company can usually set up signing by mail or with a notary near you, or your spouse may be able to sign with a power of attorney. Ask base legal for help with that."),
         ("The house has code violations. Can it still be sold?", "Yes. Fines and liens get sorted out through the title company at closing. Tell us about them early."),
         ("Can I sell with a tenant in the house?", "Yes. We buy rentals with tenants in place, and the lease is handled as part of the sale."),
         ("How late is too late?", "Once the auction is over, your options drop fast. If you have a sale date, call today. We can't promise every house can close in time, but we'll tell you quickly.")]),
}
