<template>
  <q-layout
    view="hHh Lpr lff"
    container
    style="height: 100vh"
    class="shadow-2 rounded-borders"
  >
    <q-header class="bg-primary">
      <q-toolbar>
        <q-btn flat round dense icon="menu" @click="drawer = !drawer" />
        <q-space />

        <q-input
          ref="mainfilterRef"
          :model-value="searchText"
          bg-color="grey"
          dark
          dense
          standout
          debounce="200"
        >
          <template #append>
            <q-icon v-if="searchText === ''" name="search" />
            <q-icon
              v-else
              name="clear"
              class="cursor-pointer"
              @click="searchText = ''"
            />
          </template>
        </q-input>
      </q-toolbar>
    </q-header>

    <q-drawer
      v-model="drawer"
      show-if-above
      :width="80"
      :breakpoint="250"
      bordered
      class="bg-grey-2"
    >
      <q-scroll-area class="fit">
        <q-list>
          <template v-for="(menuItem, index) in menuList" :key="index">
            <q-item
              v-ripple
              class="q-pa-none q-py-sm"
              clickable
              @click="retrieveValues(menuItem)"
            >
              <q-item-section size="sm" top class="text-caption">
                <q-icon
                  :color="menuItem.color"
                  class="q-mx-auto"
                  size="sm"
                  :name="menuItem.icon"
                />
                <div class="q-mx-auto">
                  {{ menuItem.label }}
                </div>
              </q-item-section>
            </q-item>
            <q-separator v-if="menuItem.separator" :key="'sep' + index" />
          </template>
          <q-separator key="seperator" />
          <q-item v-ripple class="q-pa-none q-py-sm" clickable>
            <q-item-section
              size="sm"
              top
              class="text-caption"
              @click="selected_menuItem = 'addhome'"
            >
              <q-icon
                color="blue-10"
                class="q-mx-auto"
                size="sm"
                name="add_home"
              />
              <div class="q-mx-auto">홈화면 추가</div>
            </q-item-section>
          </q-item>
          <q-separator key="seperator" />
          <q-item
            v-ripple
            class="q-pa-none q-py-sm"
            clickable
            @click="showMessenger()"
          >
            <!-- Make code for 문의하기 -->
            <q-item-section size="sm" top class="text-caption">
              <q-icon color="purple" class="q-mx-auto" size="sm" name="help" />
              <div class="q-mx-auto">제보</div>
            </q-item-section>
          </q-item>
        </q-list>
      </q-scroll-area>
    </q-drawer>
    <q-page-container v-if="selected_menuItem != 'addhome'" class="q-pb-xl">
      <div class="row justify-between">
        <div class="q-my-auto text-xs">
          <q-btn
            v-if="is_bookmark_only"
            square
            color="red"
            icon="close"
            size="sm"
            label="필터해제"
            stack
            @click="
              is_bookmark_only = false;
              filterRows();
            "
          />
          총
          {{ filteredRows.length }}개의 결과
        </div>
        <div>
          <q-btn
            v-if="!is_bookmark_only && !isBookmarkEmpty"
            square
            color="dark"
            icon="bookmarks"
            size="sm"
            label="저장목록"
            stack
            @click="
              is_bookmark_only = true;
              filterRows();
            "
          />
        </div>
      </div>
      <div
        v-if="filteredRows.length == 0 && isSearched"
        class="text-center text-lg text-red-600"
      >
        검색결과가 없습니다.
      </div>
      <table id="table">
        <template v-if="selected_menuItem.label">
          <thead>
            <template v-if="selected_menuItem.label == '보드게임'">
              <template v-for="(header, index) in headers">
                <th v-if="index != 4" :key="index" scope="col">
                  {{ header }}
                </th>
              </template>
            </template>
            <template
              v-for="(header, index) in headers"
              v-else-if="selected_menuItem.label != '키즈문화'"
            >
              <th v-if="header != '링크'" :key="index" scope="col">
                {{ header }}
              </th>
            </template>
            <template v-for="(header, index) in headers" v-else>
              <th v-if="header != '링크'" :key="index" scope="col">
                {{ header }}
              </th>
            </template>
          </thead>
          <tbody>
            <tr
              v-for="(row, index) in filteredRows"
              :key="index"
              :class="index % 2 == 0 ? 'bg-gray-200' : ''"
            >
              <PlaceItem
                :key="row[1]"
                :is-mobile="isMobile"
                :label="selected_menuItem.label"
                :headers="headers"
                :row="row"
              >
                <!-- <template #prepend_mobile>
                  <q-icon
                    class="bookmark_icon cursor-pointer"
                    :name="
                      bookmark_places[row[1]] ? 'bookmark' : 'bookmark_outline'
                    "
                    size="sm"
                    @click="bookmark_place(row)"
                  />
                </template>
                <template #prepend>
                  <td data-label="북마크">
                    <q-icon
                      class="cursor-pointer"
                      :name="
                        bookmark_places[row[1]]
                          ? 'bookmark'
                          : 'bookmark_outline'
                      "
                      size="sm"
                      @click="bookmark_place(row)"
                    />
                  </td>
                </template> -->
              </PlaceItem>
            </tr>
          </tbody>
        </template>
      </table>
    </q-page-container>
    <q-page-container v-else class="q-pb-xl">
      <AddHome />
    </q-page-container>
  </q-layout>
</template>
<script>
import PlaceItem from '@/components/PlaceItem.vue';
import AddHome from '@/views/AddHome.vue';

export default {
  name: 'App',
  components: {
    PlaceItem,
    AddHome,
  },
  data() {
    return {
      is_bookmark_only: false,
      drawer: false,
      bookmark_places: {},
      filteredRows: [],
      menuList: [
        // {
        //   color: 'grey-10',
        //   icon: 'local_library',
        //   label: '도서관교육',
        //   separator: false,
        // },
        {
          label: 'sns정보',
          color: 'green-10',
          icon: 'map',
          separator: false,
        },
        {
          color: 'grey-10',
          label: '이달의행사',
          icon: 'event',
          separator: false,
        },
        {
          color: 'blue-10',
          icon: 'pool',
          label: '물놀이',
          separator: false,
        },
        {
          color: 'brown-10',
          icon: 'local_cafe',
          label: '대형카페',
          separator: false,
        },
        {
          color: 'green-14',
          icon: 'place',
          label: '호남아이랑',
          separator: false,
        },
        {
          color: 'blue-grey-14',
          icon: 'games',
          label: '보드게임',
          separator: false,
        },
        {
          color: 'blue-grey-14',
          icon: 'restaurant',
          label: '키즈식당',
          separator: false,
        },
        {
          color: 'yellow-10',
          icon: 'child_care',
          label: '키즈문화',
          separator: false,
        },
        {
          color: 'green-14',
          icon: 'forest',
          label: '유아숲',
          separator: false,
        },
      ],
      selected_menuItem: '',
      isSearched: false,
      searchText: '',
      table: {
        columns: [],
        rows: [],
        pageSize: 200,
      },
      headers: [],
      rows: [],
    };
  },
  computed: {
    isMobile() {
      console.log(this.$q.screen.width);
      return this.$q.screen.width <= 600;
    },
    isBookmarkEmpty() {
      if (Object.keys(this.bookmark_places).length === 0) {
        return true;
      } else {
        return !Object.values(this.bookmark_places).some((v) => v != false);
      }
    },
  },
  watch: {
    searchText() {
      this.filterRows();
    },
  },
  async created() {
    this.selected_menuItem = this.menuList[0];
    if (this.selected_menuItem.label != '도서관교육') {
      const values = await this.axios
        .get(
          `https://sheets.googleapis.com/v4/spreadsheets/1Sru_57UKdy8QfjD8brkR3rs8CCPC64SIwr2_g61CWCw/values/${this.selected_menuItem.label}/?key=AIzaSyCh7rOV5pXSosUvdwENtockIf0H9XAGCyY`,
        )
        .then((response) => {
          return response.data.values;
        });
      this.headers = values[0];
      this.rows = values.slice(1);
      this.rows.sort((a, b) => {
        return new Date(b[0]) - new Date(a[0]);
      });
      this.filteredRows = this.rows;

      if (
        localStorage['kirang__bookmark_places_' + this.selected_menuItem.label]
      ) {
        const bookmark_json = JSON.parse(
          localStorage[
            'kirang__bookmark_places_' + this.selected_menuItem.label
          ],
        );
        this.bookmark_places = Object.entries(bookmark_json).filter((el) => {
          if (el[1] == true) {
            return `{${el[0]}:${el[1]}`;
          }
        });
      } else {
        this.bookmark_places = [];
      }
      this.bookmark_places = Object.fromEntries(this.bookmark_places);
    }
    let timer;
    this.$nextTick(() => {
      const el = this.$refs.mainfilterRef.getNativeElement();
      el.addEventListener('input', (e) => {
        if (timer) {
          clearTimeout(timer);
        }
        timer = setTimeout(() => {
          this.searchText = e.target.value;
        }, 50);
      });
    });
  },
  methods: {
    async retrieveValues(menuItem) {
      localStorage['kirang__bookmark_places_' + this.selected_menuItem.label] =
        JSON.stringify(this.bookmark_places);
      this.selected_menuItem = menuItem;
      if (
        localStorage['kirang__bookmark_places_' + this.selected_menuItem.label]
      ) {
        this.bookmark_places = JSON.parse(
          localStorage[
            'kirang__bookmark_places_' + this.selected_menuItem.label
          ],
        );
      } else {
        this.bookmark_places = {};
      }
      if (menuItem.label == '도서관교육') {
        return;
      }
      const url = `https://sheets.googleapis.com/v4/spreadsheets/1Sru_57UKdy8QfjD8brkR3rs8CCPC64SIwr2_g61CWCw/values/${this.selected_menuItem.label}/?key=AIzaSyCh7rOV5pXSosUvdwENtockIf0H9XAGCyY`;

      const values = await this.axios.get(url).then((response) => {
        return response.data.values;
      });
      this.headers = values[0];
      this.rows = values.slice(1);
      this.filteredRows = this.rows;
      this.filterRows();
      const elmnt = document.querySelector('.q-page-container');
      elmnt.scrollIntoView({
        block: 'start',
        inline: 'nearest',
      });
    },
    bookmark_place(row) {
      this.bookmark_places[row[1]] = !this.bookmark_places[row[1]];
      localStorage['kirang__bookmark_places_' + this.selected_menuItem.label] =
        JSON.stringify(this.bookmark_places);
    },
    showMessenger() {
      // eslint-disable-next-line no-undef
      ChannelIO('showMessenger');
    },
    filterRows() {
      const searchText = this.searchText;
      let result = this.rows;
      if (this.is_bookmark_only) {
        this.bookmark_places = localStorage[
          'kirang__bookmark_places_' + this.selected_menuItem.label
        ]
          ? JSON.parse(
              localStorage[
                'kirang__bookmark_places_' + this.selected_menuItem.label
              ],
            )
          : localStorage[
              'kirang__bookmark_places_' + this.selected_menuItem.label
            ];
        if (searchText) {
          this.isSearched = true;
          result = result.filter((el) => {
            if (this.bookmark_places[el[1]]) {
              for (const text of el) {
                if (text.indexOf(searchText) > -1) {
                  return el;
                }
              }
            }
          });
        } else {
          this.isSearched = true;
          result = result.filter((el) => {
            if (this.bookmark_places[el[1]]) {
              return el;
            }
          });
        }
      } else {
        if (searchText) {
          this.isSearched = true;
          result = result.filter((el) => {
            for (const text of el) {
              if (text.indexOf(searchText) > -1) {
                return el;
              }
            }
          });
        }
      }
      // if (searchText) {
      //   this.isSearched = true;
      //   result = result.filter((el) => {
      //       for (const text of el) {
      //         if (text.indexOf(searchText) > -1) {
      //           return el;
      //         }
      //       }
      //   });
      // }
      this.filteredRows = result;
    },
  },
};
</script>
<style>
table {
  border: 1px solid #ccc;
  border-collapse: collapse;
  margin: 0;
  padding: 0;
  table-layout: fixed;
  white-space: pre-wrap;
}

table caption {
  font-size: 1.5em;
  margin: 0.5em 0 0.75em;
}

table tr {
  border: 1px solid #ddd;
  padding: 0.35em;
}

table th,
table td {
  padding: 0.625em;
  text-align: left;
  font-size: 1em;
}

table th {
  font-size: 1em;
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

@media screen and (max-width: 600px) {
  .bookmark_icon {
    position: absolute;
    left: 0px;
  }

  table {
    border: 0;
    min-width: 100%;
    min-width: -webkit-fill-available;
  }

  table caption {
    font-size: 1.3em;
  }

  table thead {
    border: none;
    clip: rect(0 0 0 0);
    height: 1px;
    margin: -1px;
    overflow: hidden;
    padding: 0;
    position: absolute;
    width: 1px;
  }

  table tr {
    border-bottom: 2px solid #ddd;
    display: block;
  }

  table td {
    border-bottom: 1px solid #ddd;
    display: block;
    font-size: 1em;
    text-align: right;
  }

  table td::before {
    /*
    * aria-label has no advantage, it won't be read inside a table
    content: attr(aria-label);
    */
    content: attr(data-label);
    float: left;
    font-weight: bold;
    text-transform: uppercase;
  }

  table td:last-child {
    border-bottom: 0;
  }
}

/* general styling */
body {
  font-family: 'Open Sans', sans-serif;
  line-height: 1.25;
}
</style>
