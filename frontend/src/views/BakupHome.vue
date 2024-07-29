<template>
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
        <th>북마크</th>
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
            <template #prepend_mobile>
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
                    bookmark_places[row[1]] ? 'bookmark' : 'bookmark_outline'
                  "
                  size="sm"
                  @click="bookmark_place(row)"
                />
              </td>
            </template>
          </PlaceItem>
        </tr>
      </tbody>
    </template>
  </table>
</template>

<script>
import PlaceItem from '@/components/PlaceItem.vue';

export default {
  name: 'App',
  components: {
    PlaceItem,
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
          color: 'brown-10',
          icon: 'local_cafe',
          label: '대형카페',
          separator: false,
        },
        {
          color: 'blue-10',
          icon: 'pool',
          label: '물놀이장',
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
      }
      this.bookmark_places = Object.fromEntries(this.bookmark_places);
    }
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
