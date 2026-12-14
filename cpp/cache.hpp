#pragma once
#include <list>
#include <vector>
#include <optional>
#include <cstdint>
#include <stdexcept>
using Line=std::int64_t;
struct Cache{using Entry=std::pair<Line,bool>;std::vector<std::list<Entry>> sets;unsigned ways;Cache(unsigned s=64,unsigned w=4):sets(s),ways(w){if(!s||!w)throw std::invalid_argument("geometry");}
bool contains(Line l){for(auto e:sets[l%sets.size()])if(e.first==l)return true;return false;}
std::pair<bool,bool> access(Line l){auto &s=sets[l%sets.size()];for(auto i=s.begin();i!=s.end();++i)if(i->first==l){bool p=i->second;s.erase(i);s.emplace_back(l,false);return {true,p};}return {false,false};}
std::optional<Entry> fill(Line l,bool p){if(contains(l))return {};auto &s=sets[l%sets.size()];std::optional<Entry> ev;if(s.size()==ways){ev=s.front();s.pop_front();}if(p)s.emplace_front(l,p);else s.emplace_back(l,p);return ev;}
};
