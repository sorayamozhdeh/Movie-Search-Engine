import nltk
nltk.download('punkt_tab')
nltk.download('stopwords')
from nltk.stem import PorterStemmer
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from collections import Counter
import codecs
import sys
print(sys.executable)
from bs4 import BeautifulSoup
import csv
import json
from requests import get
import time
import random
import re
import math
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

urls=["https://raw.githubusercontent.com/CriMenghini/ADM/master/2019/Homework_3/data/movies1.html",
     "https://raw.githubusercontent.com/CriMenghini/ADM/master/2019/Homework_3/data/movies2.html",
     "https://raw.githubusercontent.com/CriMenghini/ADM/master/2019/Homework_3/data/movies3.html"]
list_links=[] #list of movies links
headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}
for i in urls:
  page=get(i,headers=headers)
  html_soup=BeautifulSoup(page.text,"html.parser")
  moveis_link=html_soup.find_all("a")
  print(moveis_link[0])
  for j in moveis_link:
    list_links.append(j.text)
print(list_links[0])
a=random.randint(1,5) #generate random argument for time sleep
for k in range(0,100):
  page=get(list_links[k],headers=headers)
  time.sleep(a) #to avoid bing blocked by wikipedia
  html=page.content
  print(page.status_code)
  if page.status_code==200:
     with open("/home/sorayya/PycharmProjects/pythonProject3/mab/article_"+str(k)+".html","wb") as file:
       file.write(html)
  else:
    time.sleep(120) #if the exception happens
    page=get(list_links[k])
    with open("/home/sorayya/PycharmProjects/pythonProject3/mab/article_"+str(k)+".html","wb") as file:
       file.write(html)

dicts_list = [] #save dict1s in list
csv_list = [] #save tsv files content
test1=[] ################
for i in range(0,100):
    dict1 = {} #dictionary of each movie info
    f = codecs.open("/home/sorayya/PycharmProjects/pythonProject3/mab/article_" + str(i) + ".html", 'r', 'utf-8')
    m = f.read()
    document = BeautifulSoup(m, "html.parser")
    title = document.find("h1")
    film_name = document.find("th", class_="infobox-above summary")
    infobox = document.find("table", class_="infobox vevent")
    if title == None:
        dict1["title"] = "NA"
    else:
        dict1["title"] = title.text
    all_p = document.find_all("p")
    if len(all_p)>1 and len(all_p[0])<=1:
        intro = all_p[1]
        if intro == None:
            dict1["intro"] = "NA"
        else:
            dict1["intro"] = intro.text.strip()
    elif len(all_p)==1:
        intro = all_p[0]
        if intro == None:
            dict1["intro"] = "NA"
        else:
            dict1["intro"] = intro.text.strip()
    elif len(all_p)<1:
        dict1["intro"] = "NA"

    else:
        intro = all_p[0]
        if intro == None:
            dict1["intro"] = "NA"
        else:
            dict1["intro"] = intro.text.strip()
    pl = document.select_one('#Plot')
    if pl==None:
        pl0=document.select_one('#Plot_summary')
        if pl0!=None:
            pl1=pl0.find_parent('h2')
            if pl1!=None:
                pl2=pl1.find_next_sibling()
                if pl2!=None:
                    dict1["plot"] = pl2.text
                else:
                    dict1["plot"] = "NA"
            else:
                pl2="NA"
                dict1["plot"] = pl2
        else:
            dict1["plot"]="NA"
    else:
        pl0=pl.find_parent('h2')
        if pl0!=None:
            pl1=pl0.find_next_sibling()
            if pl1!= None:
                dict1["plot"]=pl1.text
            else:
                dict1["plot"] = "NA"
        else:
            dict1["plot"]="NA"

    if film_name == None:
        dict1["film_name"] = "NA"
    else:
        dict1["film_name"] = film_name.text
    info = ["film_name", "Directed by", "Prodused by", "Written by", "Starring", "Music", "Release date",
            "Running time", "Country", "Language", "Budget"]
    if infobox != None:
        t = infobox.find_all("tr")
        for i2 in t[2:]:
            n = i2.find("th")
            m = i2.find("td")
            if n == None or m == None:
                dict1["infobox"] = "NA"
            elif n.text in info:
                dict1[n.text] = m.text
            else:
                dict1["infobox"] = "NA"
        for inf in info:
            if inf not in dict1.keys():
                dict1[inf] = "NA"
    # print(dict1)
    dicts_list.append(dict1)
# print(dicts_list)
for ii in range(len(dicts_list)):
    try:
        with open("/home/sorayya/PycharmProjects/pythonProject3/mab/names" + str(ii) + ".tsv", "wt")as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=dicts_list[ii], delimiter="\t")
            writer.writerow(dicts_list[ii])
        with open("/home/sorayya/PycharmProjects/pythonProject3/mab/names" + str(ii) + ".tsv", "r")as csvfile:
            r = csvfile.read()
            csv_list.append(r)
    except:
        continue

porter = PorterStemmer() #to find stem of words for example:played--> play
new_sentence = [] #list of l1 lists
print(new_sentence)
words_list = [] #list of all movies words
# union = []
list_l3 = [] #list of l3
list_from_l3 = [] #list of dictionary that keys are words, and values are number of repetition of word in list l3
l1_list = [] #list of l1
rep_w_list = [] #list of repition if all words
list_l4 = [] #list of words without repition
for i in range(0,100):
    file = open("/home/sorayya/PycharmProjects/pythonProject3/mab/names" + str(i) + ".tsv", 'r')
    read_file = file.read()
    token_words = word_tokenize(read_file) #split the sentences and save in a list
    stop_words = set(stopwords.words('english') + ["it", "It", "at", "At", "the", "The", "in", "In"]) #remove dispensable words
    punctuations = '''!()-[]{};:''",<>./?@#$%^&*_~''' #remove dispensable characters
    l1 = [] #list of words without repition
    l2 = [] #list of words without repition
    l3 = [] #list of preprocessing all documents without stemming
    l4 = [] #list of words without repition
    from_l3 = [] #remove words that repeat in token words list
    for word in token_words:
        if word not in stop_words:
            if word not in punctuations:
                l3.append(word.lower())
                if word not in l1:
                    l1.append(word.lower())
                    l1.append(porter.stem(word.lower()))
                if word not in l4:
                    l4.append(word)
    l1_list.append(l1)
    from_keys = dict.fromkeys(l1, 0)
    for g in l3:
        from_keys[g] += 1
    list_from_l3.append(from_keys)

    for q, c in from_keys.items():
        rep_w_list.append(c)

    # for word1 in l3:
    #     if word1 not in union:
    #         union.append(word1)
    list_l3.append(l3)
    list_l4.append(set(l4))
    for k in l1:
        if k not in l2:
            l2.append(k)
    new_sentence.append(l2)
    for l in l2:
        if l not in words_list:
            words_list.append(l)
    for word in token_words:
        if word not in stop_words:
            if word not in punctuations:
                if word not in from_l3:
                    from_l3.append(word)
words_dict = {} #create first inverted index
num = 0
# print(words_list)
for i in words_list:
    num += 1
    words_dict[num] = i
with open('/home/sorayya/PycharmProjects/pythonProject3/mab/names.json', 'w') as write_file:
    json.dump(words_dict, write_file)
with open('/home/sorayya/PycharmProjects/pythonProject3/mab/names.json', "r") as read_file:
    words_dict1 = json.load(read_file)
dict2 = {} #second inverted index
for i, v in words_dict.items():
    result = [i1 for (i1, v1) in enumerate(new_sentence) for (i2, v2) in enumerate(v1) if v2 == v] #list of index movies that containes the word
    dict2["term_id_" + str(i)] = [h for h in result]
with open('/home/sorayya/PycharmProjects/pythonProject3/mab/term1.json', 'w') as write_file:
    json.dump(dict2, write_file)
with open('/home/sorayya/PycharmProjects/pythonProject3/mab/term1.json', "r") as read_file:
    words_dict2 = json.load(read_file)


query = input(" Enter the query : ")
query = query.lower()
query = query.strip()
wordlist = query.split()
result1=[] #list of index movies that containes the word **
for i in wordlist:
    result1 += [i1 for (i1, v1) in enumerate(new_sentence) for (i2, v2) in enumerate(v1) if v2 == i]

index_list=[] #list of movies that contains all words of query
set_result1=set(result1)
for each in set_result1: #**
    if result1.count(each)==len(wordlist):
        index_list.append(each)

query_dict={} #a dictionary of title,intro,wikipedia url
t_list=[] #contains the title of indexes movies
intro_list=[] #contains the intro of indexes movies
url_list=[] #contains the url of indexes movies
for film_index in index_list:
    query_dict[film_index]= {}
    query_dict[film_index]["title"]=dicts_list[film_index]['title']
    t_list.append(dicts_list[film_index]['title'])
    query_dict[film_index]["intro"] = dicts_list[film_index]['intro']
    intro_list.append(dicts_list[film_index]['intro'])
    query_dict[film_index]["wikipedia url"] = list_links[film_index]
    url_list.append(list_links[film_index])
'''columns=['title', 'intro','wikipedia url']
myTable = PrettyTable()

val_t=[] #for create columns of titles
val_in=[] #for create columns of intro
val_url=[] #for create columns of url


for i in query_dict:
    val_t.append(query_dict[i]["title"])
for i in query_dict:
    val_in.append(query_dict[i]["intro"])
for i in query_dict:
    val_url.append(query_dict[i]["wikipedia url"])

myTable.add_column(columns[0],val_t)
myTable.add_column(columns[1],val_in)
myTable.add_column(columns[2],val_url)
print(myTable)
'''
def tfidf(rep_w, all_w, all_duc, contain_duc):
    import math
    tf = rep_w / all_w
    idf = math.log(all_duc / contain_duc)
    tfidf = tf * idf
    return tfidf

idf_dict = dict.fromkeys(dict2, 0)
for key, value in dict2.items():
    if len(value) >= 1:
        for v5 in value:
            idf_dict[key] += 1
all_duc1 = len(list_from_l3)
all_word_list = [] #list of len each movie's words
for i in l1_list:
    all_word1 = len(i)
    all_word_list.append(all_word1)
# s1_list = []
# tfidf_list = []
res_list = [] #list of indexes
dict3 = {} # a dictionary that keys are term id and values are movie's index and word's tfidf
for i , v in words_dict.items():
    result = [i1 for (i1, v1) in enumerate(new_sentence) for (i2, v2) in enumerate(v1) if v2 == v]
    res_list.append(result)
    s1_list_1 = [] #list of movie's index and word's tfidf
    for s, m in enumerate(res_list[i - 1]):
        all_word = all_word_list[m]
        all_duc = all_duc1
        rep_w = list_from_l3[m][v]
        contain_duc = len(result)
        s1 = (m, tfidf(rep_w, all_word, all_duc, contain_duc))
        s1_list_1.append(s1)
    dict3["term_id_" + str(i)] = s1_list_1


with open('/home/sorayya/PycharmProjects/pythonProject3/mab/term1.json', "r") as read_file:
    words_dict3 = json.load(read_file)


def calculate_cosine_similarity(query, dicts_list, list_l4, list_links):
    query = query.lower().strip()
    wordlist2 = query.split()

    result2 = []
    for i in wordlist2:
        result2 += [i1 for i1, v1 in enumerate(new_sentence) for i2, v2 in enumerate(v1) if v2 == i]

    cosine_list = []
    index_list2 = []
    set_result2 = set(result2)
    for each in set_result2:
        if result2.count(each) == len(wordlist2):
            index_list2.append(each)

    query_dict2 = {}
    for ind2 in index_list2:
        l4_set = list_l4[ind2]
        l_q1 = []
        l_q2 = []
        rvector = l4_set.union(set(wordlist2))
        for w in rvector:
            if w in l4_set:
                l_q1.append(1)
            else:
                l_q1.append(0)
            if w in wordlist2:
                l_q2.append(1)
            else:
                l_q2.append(0)

        c = 0
        for i in range(len(rvector)):
            c += l_q1[i] * l_q2[i]
        cosine = c / float((sum(l_q1) * sum(l_q2)) ** 0.5)
        dicts_list[ind2]["cosine"] = '%.2f' % cosine
        cosine_list.append('%.2f' % cosine)

        query_dict2[ind2] = {
            "title": dicts_list[ind2]['title'],
            "intro": dicts_list[ind2]['intro'],
            "wikipedia url": list_links[ind2],
            "cosine": dicts_list[ind2]['cosine']
        }

    return query_dict2


def display_results():
    query = query_entry.get()
    result_dict = calculate_cosine_similarity(query, dicts_list, list_l4, list_links)

    for row in tree.get_children():
        tree.delete(row)

    sorted_results = sorted(result_dict.items(), key=lambda x: x[1]['cosine'], reverse=True)[:10]

    for _, data in sorted_results:
        tree.insert("", "end", values=(data["title"], data["intro"], data["wikipedia url"], data["cosine"]))


film = tk.Tk()
film.title("Movie Search")

query_label = tk.Label(film, text="Enter your query:")
query_label.pack(padx=10, pady=5)

query_entry = tk.Entry(film, width=50)
query_entry.pack(padx=10, pady=5)

search_button = tk.Button(film, text="Search", command=display_results)
search_button.pack(padx=10, pady=10)

columns = ('Title', 'Intro', 'Wikipedia URL', 'Cosine Similarity')
tree = ttk.Treeview(film, columns=columns, show='headings')
tree.pack(padx=10, pady=10)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=200)

film.mainloop()



